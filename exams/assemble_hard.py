#!/usr/bin/env python3
"""Append the hard question set and build the next exams from unused items."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import build_exam
from hard_data import QUESTIONS

ROOT = Path(__file__).resolve().parent
BANK_PATH = ROOT / "bank.json"
LEDGER_PATH = ROOT / "ledger.json"


def assign_ids(existing: list[dict], fresh: list[dict]) -> None:
    mc = max((int(item["id"].rsplit("-", 1)[-1]) for item in existing if "-mc-" in item["id"]), default=0)
    pr = max((int(item["id"].rsplit("-", 1)[-1]) for item in existing if "-pr-" in item["id"]), default=0)
    for question in fresh:
        if question["type"] == "multiple_choice":
            mc += 1
            question["id"] = f"sy0701-mc-{mc:03d}"
        else:
            pr += 1
            question["id"] = f"sy0701-pr-{pr:03d}"


def write_catalog(ledger: dict) -> None:
    exams = []
    for version in ledger.get("versions", []):
        exams.append(
            {
                "id": f"sy0-701-v{version['version']}",
                "version": version["version"],
                "file": version["file"],
                "question_count": 90,
            }
        )
    build_exam.write_json(ROOT / "versions" / "catalog.json", {"exams": exams})


def minimums():
    required = {}
    for domain, quota in build_exam.DOMAIN_QUOTA.items():
        projects = build_exam.PROJECT_CAP[domain] * 10
        required[domain] = {
            "project": projects,
            "multiple_choice": (quota - build_exam.PROJECT_CAP[domain]) * 10,
        }
    return required


def main() -> int:
    bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
    fresh = [dict(question) for question in QUESTIONS]
    counts = Counter((question["domain"], question["type"]) for question in fresh)
    short = []
    for domain, types in minimums().items():
        for kind, need in types.items():
            have = counts[(domain, kind)]
            if have < need:
                short.append(f"domain {domain} {kind}: have {have}, need at least {need}")
    if short:
        sys.exit("Hard set cannot fill ten exams:\n" + "\n".join(short))
    assign_ids(bank, fresh)
    combined = bank + fresh
    errors = build_exam.validate_bank(combined)
    if errors:
        sys.exit("Hard set is invalid:\n" + "\n".join(errors[:50]))
    counts = Counter((question["domain"], question["type"]) for question in fresh)
    print("new questions", len(fresh))
    for key in sorted(counts):
        print(f"  domain {key[0]} {key[1]}: {counts[key]}")
    BANK_PATH.write_text(json.dumps(combined, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    target = 1 + 10
    while len(ledger["versions"]) < target:
        bank = json.loads(BANK_PATH.read_text(encoding="utf-8"))
        exam = build_exam.build(bank, ledger)
        print(
            f"built {exam['exam_id']}: {exam['type_counts']} domains {exam['domain_counts']}"
        )
        ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
    write_catalog(ledger)
    print(build_exam.status_report(json.loads(BANK_PATH.read_text(encoding="utf-8")), ledger))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
