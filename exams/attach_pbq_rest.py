"""Turn the remaining written project questions into performance-based items."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def tidy(text):
    text = text.replace("'", "").replace('"', "")
    text = re.sub(r"\s+", " ", text).strip().rstrip(".")
    text = text.replace(" ,", ",")
    if len(text) > 155:
        text = text[:155].rsplit(" ", 1)[0]
    if not text:
        return text
    return text[0].upper() + text[1:]


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def flip(point):
    raw = point.strip().rstrip(".")
    matched = re.match(r"^(.*?),\s+not\s+(.+)$", raw, re.I)
    if matched:
        return tidy(f"Use {matched.group(2)} instead")
    matched = re.match(r"^(.*)\b(is|are) not\b\s+(.+)$", raw, re.I)
    if matched:
        return tidy(f"{matched.group(1)}{matched.group(2)} {matched.group(3)}")
    matched = re.match(r"^(.*)\bis rejected(?:\s+as\s+(.+))?$", raw, re.I)
    if matched:
        if matched.group(2):
            return tidy(f"{matched.group(1)} as {matched.group(2)}")
        return tidy(matched.group(1))
    return None


def negate(point):
    raw = point.strip().rstrip(".")
    for separator in (" and ", " or "):
        if raw.count(separator) == 1:
            left, right = raw.split(separator, 1)
            flipped_left = negate_clause(left)
            flipped_right = negate_clause(right)
            if flipped_left and flipped_right:
                flipped_right = flipped_right[0].lower() + flipped_right[1:]
                return tidy(f"{flipped_left}{separator}{flipped_right}")
    return negate_clause(raw)


def negate_clause(point):
    raw = point.strip().rstrip(".")
    if re.search(r"\bnot\b|\bno longer\b|\bcannot\b", raw, re.I):
        swaps = [
            (r"\bno longer\b", "still"),
            (r"\bcannot\b", "can"),
            (r"\bis not\b", "is"),
            (r"\bare not\b", "are"),
        ]
        for pattern, replacement in swaps:
            if re.search(pattern, raw, re.I):
                return tidy(re.sub(pattern, replacement, raw, count=1, flags=re.I))
    swaps = [
        (r"\bis required\b", "is optional"),
        (r"\bare required\b", "are optional"),
        (r"\bmust be\b", "need not be"),
        (r"\bmust\b", "need not"),
        (r"\brequires\b", "does not require"),
        (r"\brequire\b", "do not require"),
        (r"\bis kept\b", "is removed"),
        (r"\bbefore\b", "after"),
        (r"\bafter\b", "before"),
        (r"\bfirst\b", "last"),
        (r"\bis isolated\b", "stays online"),
        (r"\bis removed\b", "stays in place"),
        (r"\bare removed\b", "stay in place"),
        (r"\bhas an\b", "has no"),
        (r"\bhas a\b", "has no"),
        (r"\bhave an\b", "have no"),
        (r"\bhave a\b", "have no"),
        (r"\bhas\b", "has no"),
        (r"\bhave\b", "have no"),
        (r"\bexist\b", "do not exist"),
        (r"\bchange\b", "do not change"),
        (r"\binclude\b", "omit"),
        (r"\bincludes\b", "omits"),
        (r"\bstores\b", "does not store"),
        (r"\bstore\b", "do not store"),
        (r"\bmisses\b", "meets"),
        (r"\bshares\b", "does not share"),
        (r"\bkeeps\b", "does not keep"),
        (r"\bowns\b", "does not own"),
        (r"\bmoves\b", "does not move"),
        (r"\bstates\b", "does not state"),
        (r"\bcomes\b", "does not come"),
        (r"\bis\b", "is not"),
        (r"\bare\b", "are not"),
    ]
    for pattern, replacement in swaps:
        if re.search(pattern, raw, re.I):
            return tidy(re.sub(pattern, replacement, raw, count=1, flags=re.I))
    return None


def stem_wrongs(stem):
    found = []
    pattern = r"\b(?:wants to|wanted to|asks to|asked to|about to|decides to|decided to)\s+([^.]{6,120})"
    for match in re.finditer(pattern, stem, re.I):
        found.append(tidy(match.group(1)))
    return found


def wrongs(question):
    points = question["answer"]["required_points"]
    known = {norm(point) for point in points}
    chosen = []

    def add(text):
        if not text:
            return
        text = tidy(text)
        key = norm(text)
        if len(key) < 8 or key in known or any(norm(item) == key for item in chosen):
            return
        if "not not" in key or "not no" in key:
            return
        chosen.append(text)

    for item in stem_wrongs(question["stem"]):
        add(item)
    flipped = set()
    for point in points:
        opposite = flip(point)
        if opposite:
            add(opposite)
            flipped.add(point)
    if len(chosen) < 2:
        for point in points:
            if point in flipped:
                continue
            add(negate(point))
            if len(chosen) >= 3:
                break
    if len(chosen) < 2:
        for point in points:
            add(negate(point))
            if len(chosen) >= 2:
                break
    if len(chosen) < 2:
        add(tidy(re.split(r"(?<=[.!?])\s+", question["stem"].strip())[0]))
    return chosen[:3]


def match_pbq(question):
    points = question["answer"]["required_points"]
    rejected = wrongs(question)
    if len(rejected) < 2:
        raise ValueError(f"{question['id']} only produced {rejected}")
    items = []
    for index, point in enumerate(points):
        items.append({"id": f"c{index}", "text": point, "bin": "do"})
    for index, text in enumerate(rejected):
        items.append({"id": f"w{index}", "text": text, "bin": "dont"})
    task = question["task"].rstrip(".")
    return {
        "kind": "match",
        "instruction": f"{task}. Place each statement.",
        "bins": [
            {"id": "do", "label": "Belongs in the response"},
            {"id": "dont", "label": "Does not belong in the response"},
        ],
        "items": items,
    }


def order_pbq(instruction, steps):
    return {
        "kind": "order",
        "instruction": instruction,
        "steps": [{"id": f"s{index}", "text": text} for index, text in enumerate(steps)],
    }


def blanks_pbq(instruction, blanks):
    return {"kind": "blanks", "instruction": instruction, "blanks": blanks}


OVERRIDES = {
    "sy0701-pr-118": order_pbq(
        "Put the collection in order. Shutdown is not first.",
        [
            "Record the live screen if it shows useful state",
            "Capture memory",
            "Capture the disk",
            "Shut the laptop down only after memory is captured",
        ],
    ),
    "sy0701-pr-096": order_pbq(
        "Put the restore in the order that can succeed. A running process is not the success check.",
        [
            "Start the directory",
            "Start the database",
            "Start the application",
            "Treat a real login as success, not merely a running process",
        ],
    ),
    "sy0701-pr-045": order_pbq(
        "Order the findings from first to fix to last.",
        [
            "Internet-facing remote-code bug that is already being exploited",
            "Internet camera with a default password",
            "The same bug on the isolated lab host",
            "Missing banner on the internal printer",
        ],
    ),
    "sy0701-pr-122": order_pbq(
        "Order the queue from first to fix to last.",
        [
            "Exploited internet VPN bug that has a patch",
            "Internet camera with a default password",
            "The same bug on the isolated lab",
            "Missing banner on the printer",
        ],
    ),
    "sy0701-pr-216": blanks_pbq(
        "The flood takes 40 percent of a $500,000 warehouse. Fill in the corrected figures.",
        [
            {"id": "ef", "label": "Exposure factor (0.4 or 40%)", "accept": ["0.4", "40%", ".4", "40 percent"]},
            {"id": "sle", "label": "Single loss expectancy, in dollars", "mode": "money", "accept": ["200000"]},
            {"id": "full", "label": "Is the full $500,000 the single loss expectancy? Yes or no", "mode": "yesno", "accept": ["no"]},
        ],
    ),
    "sy0701-pr-207": blanks_pbq(
        "A $2,000,000 loss happens once every 10 years. Fill in the figures. The control is justified only when its cost beats the loss it removes.",
        [
            {"id": "sle", "label": "Single loss expectancy, in dollars", "mode": "money", "accept": ["2000000"]},
            {"id": "aro", "label": "Annualized rate of occurrence (decimal)", "accept": ["0.1", ".1", "0.10"]},
            {"id": "ale", "label": "Annualized loss expectancy, in dollars", "mode": "money", "accept": ["200000"]},
            {"id": "cmp", "label": "What is the control's yearly cost compared with? A short name is enough", "accept": ["ale", "annualized loss expectancy", "the loss it removes", "reduced ale"]},
        ],
    ),
    "sy0701-pr-212": blanks_pbq(
        "Payroll is intolerable after 48 hours. The plan says five days, and a backup exists. Fill in the conflict.",
        [
            {"id": "mtd", "label": "Maximum tolerable downtime, in hours", "mode": "money", "accept": ["48"]},
            {"id": "rto", "label": "The plan's recovery time, in days", "mode": "money", "accept": ["5"]},
            {"id": "meet", "label": "Does that plan meet the maximum tolerable downtime? Yes or no", "mode": "yesno", "accept": ["no"]},
            {"id": "bak", "label": "Is the existence of a backup the same thing as the recovery time? Yes or no", "mode": "yesno", "accept": ["no"]},
        ],
    ),
}


def build(question):
    if question["id"] in OVERRIDES:
        return OVERRIDES[question["id"]]
    return match_pbq(question)


def should_build(question):
    if question.get("type") != "project":
        return False
    spec = question.get("pbq") or {}
    if not spec:
        return True
    return spec.get("kind") == "match" and str(spec.get("instruction", "")).endswith("Place each statement.")


def main():
    changed = {}
    version_dir = ROOT / "versions"
    for path in sorted(version_dir.glob("sy0-701-v*.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        count = 0
        for question in payload["questions"]:
            if not should_build(question):
                continue
            question["pbq"] = build(question)
            count += 1
        if count:
            path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        changed[path.name] = count
    bank_path = ROOT / "bank.json"
    bank = json.loads(bank_path.read_text(encoding="utf-8"))
    by_id = {}
    for path in version_dir.glob("sy0-701-v*.json"):
        payload = json.loads(path.read_text(encoding="utf-8"))
        for question in payload["questions"]:
            if question.get("pbq"):
                by_id[question["id"]] = question["pbq"]
    bank_count = 0
    for question in bank:
        spec = by_id.get(question.get("id"))
        if spec and question.get("pbq") != spec:
            question["pbq"] = spec
            bank_count += 1
        elif should_build(question):
            question["pbq"] = build(question)
            bank_count += 1
    bank_path.write_text(json.dumps(bank, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(changed, "bank", bank_count)


if __name__ == "__main__":
    main()
