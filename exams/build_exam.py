#!/usr/bin/env python3
"""Build a 90-question Security+ practice exam from unused bank questions.

Questions already assigned to a version are never selected again. When the
bank cannot fill the domain quotas, the command stops and names the gaps
instead of repeating questions.
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BANK_PATH = ROOT / "bank.json"
LEDGER_PATH = ROOT / "ledger.json"
VERSION_DIR = ROOT / "versions"

DOMAIN_QUOTA = {"1": 11, "2": 20, "3": 16, "4": 25, "5": 18}
PROJECT_CAP = {"1": 2, "2": 4, "3": 3, "4": 6, "5": 5}
EXAM_SIZE = sum(DOMAIN_QUOTA.values())
MIN_PROJECTS = 18


def load_json(path: Path, default: object) -> object:
    if not path.is_file():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def normalize(text: str) -> str:
    lowered = text.lower()
    lowered = re.sub(r"[^a-z0-9\s]", " ", lowered)
    return re.sub(r"\s+", " ", lowered).strip()


def validate_bank(questions: list[dict]) -> list[str]:
    errors: list[str] = []
    ids: set[str] = set()
    facts: set[str] = set()
    stems: set[str] = set()
    for question in questions:
        qid = question.get("id", "")
        fact = question.get("fact_key", "")
        stem = normalize(question.get("stem", ""))
        domain = str(question.get("domain", ""))
        objective = str(question.get("objective", ""))
        if not qid or qid in ids:
            errors.append(f"duplicate or empty id: {qid}")
        ids.add(qid)
        if not fact or fact in facts:
            errors.append(f"duplicate or empty fact_key: {fact}")
        facts.add(fact)
        if not stem or stem in stems:
            errors.append(f"duplicate or empty stem on {qid}")
        stems.add(stem)
        if domain not in DOMAIN_QUOTA:
            errors.append(f"{qid} has unknown domain {domain}")
        elif not objective.startswith(domain + "."):
            errors.append(f"{qid} objective {objective} is outside domain {domain}")
        kind = question.get("type")
        if kind == "multiple_choice":
            choices = question.get("choices") or []
            keys = [choice.get("id") for choice in choices]
            if len(choices) != 4 or len(set(keys)) != 4:
                errors.append(f"{qid} needs four unique choices")
            if question.get("answer") not in keys:
                errors.append(f"{qid} answer is not one of its choices")
        elif kind == "project":
            answer = question.get("answer") or {}
            points = answer.get("required_points") if isinstance(answer, dict) else None
            if not isinstance(answer, dict) or not str(answer.get("model_answer", "")).strip():
                errors.append(f"{qid} needs a model_answer")
            if not isinstance(points, list) or len(points) < 3:
                errors.append(f"{qid} needs at least three required_points")
        else:
            errors.append(f"{qid} has unknown type {kind}")
        if not str(question.get("explanation", "")).strip():
            errors.append(f"{qid} needs an explanation")
    return errors


def round_robin(items: list[dict], count: int) -> list[dict] | None:
    buckets: dict[str, list[dict]] = {}
    for item in items:
        buckets.setdefault(str(item["objective"]), []).append(item)
    for bucket in buckets.values():
        bucket.sort(key=lambda question: question["id"])
    picked: list[dict] = []
    while len(picked) < count and any(buckets.values()):
        for objective in sorted(buckets):
            bucket = buckets[objective]
            if bucket and len(picked) < count:
                picked.append(bucket.pop(0))
    if len(picked) < count:
        return None
    return picked


def select_questions(unused: list[dict]) -> tuple[list[dict] | None, list[str]]:
    problems: list[str] = []
    selected: list[dict] = []
    for domain, quota in DOMAIN_QUOTA.items():
        pool = [question for question in unused if str(question["domain"]) == domain]
        projects = [question for question in pool if question["type"] == "project"]
        choices = [question for question in pool if question["type"] == "multiple_choice"]
        project_count = min(PROJECT_CAP[domain], len(projects), quota)
        picked_projects = round_robin(projects, project_count) or []
        if len(picked_projects) != project_count:
            problems.append(f"domain {domain}: not enough project questions")
            continue
        needed = quota - len(picked_projects)
        picked_choices = round_robin(choices, needed)
        if picked_choices is None:
            problems.append(
                f"domain {domain}: need {needed} multiple-choice questions, have {len(choices)}"
            )
            continue
        selected.extend(picked_projects)
        selected.extend(picked_choices)
    project_total = sum(1 for question in selected if question["type"] == "project")
    if not problems and project_total < MIN_PROJECTS:
        problems.append(f"only {project_total} project questions selected; need at least {MIN_PROJECTS}")
    if problems:
        return None, problems
    return selected, []


def versions_possible(unused: list[dict]) -> int:
    remaining = unused
    count = 0
    while True:
        selected, problems = select_questions(remaining)
        if problems or not selected:
            return count
        used = {question["id"] for question in selected}
        remaining = [question for question in remaining if question["id"] not in used]
        count += 1


def status_report(questions: list[dict], ledger: dict) -> str:
    used = {qid for version in ledger.get("versions", []) for qid in version.get("question_ids", [])}
    unused = [question for question in questions if question["id"] not in used]
    lines = [
        f"bank {len(questions)}  used {len(used)}  unused {len(unused)}",
        f"full exams that can still be built: {versions_possible(unused)}",
    ]
    for domain, quota in DOMAIN_QUOTA.items():
        have = sum(1 for question in unused if str(question["domain"]) == domain)
        lines.append(f"  domain {domain}: {have} unused, {quota} required per exam")
    return "\n".join(lines)


def build(questions: list[dict], ledger: dict) -> dict:
    used = {qid for version in ledger.get("versions", []) for qid in version.get("question_ids", [])}
    unused = [question for question in questions if question["id"] not in used]
    selected, problems = select_questions(unused)
    if problems or not selected:
        details = "\n".join(problems) or "no questions selected"
        raise SystemExit(
            "Cannot build a new exam without repeating questions.\n"
            f"{details}\n"
            "Add new questions with exams/GENERATE_EXAM_PROMPT.md, then run this command again."
        )
    version = len(ledger.get("versions", [])) + 1
    ordered = list(selected)
    random.Random(version).shuffle(ordered)
    for number, question in enumerate(ordered, start=1):
        question["number"] = number
    domain_counts = dict(sorted(Counter(str(question["domain"]) for question in ordered).items()))
    type_counts = dict(Counter(question["type"] for question in ordered))
    exam = {
        "exam_id": f"sy0-701-v{version}",
        "title": (
            "CompTIA Security+ SY0-701 Practice Exam"
            if version == 1
            else f"Security+ SY0-701 Hard Exam {version - 1}"
        ),
        "version": version,
        "created": date.today().isoformat(),
        "question_count": len(ordered),
        "note": (
            "Unofficial practice exam for study. It is not a CompTIA exam and "
            "it does not reuse questions from earlier versions in this bank."
        ),
        "domain_counts": domain_counts,
        "type_counts": type_counts,
        "questions": ordered,
    }
    VERSION_DIR.mkdir(parents=True, exist_ok=True)
    relative = f"versions/sy0-701-v{version}.json"
    write_json(ROOT / relative, exam)
    ledger.setdefault("versions", []).append(
        {
            "version": version,
            "file": relative,
            "created": exam["created"],
            "question_ids": [question["id"] for question in ordered],
            "fact_keys": [question["fact_key"] for question in ordered],
        }
    )
    write_json(LEDGER_PATH, ledger)
    return exam


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--status", action="store_true", help="show unused questions and stop")
    parser.add_argument("--validate", action="store_true", help="check the bank and stop")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    questions = load_json(BANK_PATH, [])
    if not isinstance(questions, list) or not questions:
        sys.exit(f"No questions found in {BANK_PATH}")
    errors = validate_bank(questions)
    if errors:
        sys.exit("Bank is invalid:\n" + "\n".join(errors[:40]))
    ledger = load_json(LEDGER_PATH, {"versions": []})
    if not isinstance(ledger, dict):
        sys.exit("ledger.json is not an object")
    if args.validate or args.status:
        print(status_report(questions, ledger))
        return 0
    exam = build(questions, ledger)
    print(
        f"Wrote {VERSION_DIR / (exam['exam_id'] + '.json')} "
        f"({exam['question_count']} questions, "
        f"{exam['type_counts'].get('multiple_choice', 0)} multiple choice, "
        f"{exam['type_counts'].get('project', 0)} project)"
    )
    print(status_report(questions, ledger))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
