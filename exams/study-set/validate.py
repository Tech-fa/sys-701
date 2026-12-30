#!/usr/bin/env python3
"""Validate a part file, and its coverage file when there is one."""
import json, os, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COURSE = ROOT.parent.parent / "course"
FOLDERS = {int(d.name[:3]): d for d in COURSE.iterdir() if d.is_dir() and d.name[:3].isdigit()}
LETTER = re.compile(r"\b([Oo]ption|[Cc]hoice|[Aa]nswer) [A-E]\b|[Aa]ll of the above|[Nn]one of the above|\b(first|second|third|last) option\b")


def secs(t):
    m = re.fullmatch(r"(\d+):(\d\d)", str(t))
    return int(m[1]) * 60 + int(m[2]) if m else None


def durations():
    return {v["index"]: v["duration"] for v in json.loads((COURSE / "manifest.json").read_text())["videos"]}


def check(qs):
    err, ids, stems, dur = [], set(), set(), durations()
    longest = shortest = singles = 0
    for q in qs:
        i = q.get("id", "?")
        e = lambda m: err.append(f"{i}: {m}")
        if i in ids: e("duplicate id")
        ids.add(i)
        if q.get("stem") in stems: e("duplicate stem")
        stems.add(q.get("stem"))
        for k in ("stem", "topic", "objective", "takeaway"):
            if not str(q.get(k, "")).strip(): e(f"missing {k}")
        L = q.get("lesson")
        if L not in FOLDERS: e("bad lesson"); continue
        want = re.search(r"(\d\.\d)$", FOLDERS[L].name)
        if want and q.get("objective") != want[1]: e(f"objective should be {want[1]}")
        s = secs(q.get("at"))
        if s is None or s > dur[L]: e("bad timestamp")
        t = q.get("terms")
        if not isinstance(t, list) or not t or any(not x.get("term") or not x.get("def") for x in t): e("terms missing")
        for x in q.get("exhibits", []):
            if not x.get("title") or not x.get("text"): e("bad exhibit")
        if LETTER.search(json.dumps(q)): e("refers to an option by position/letter")
        if q.get("type") == "mc":
            c = q.get("choices", []); p = q.get("pick")
            if p not in (1, 2) or len(c) != (4 if p == 1 else 5): e("choices must be 4 (pick 1) or 5 (pick 2)"); continue
            if sum(x.get("correct") is True for x in c) != p: e("number of correct choices != pick")
            if p == 2 and not re.search(r"\btwo\b", q["stem"], re.I): e("stem must say Choose TWO")
            if len({x["text"].strip().lower() for x in c}) != len(c): e("duplicate choices")
            for x in c:
                if len(str(x.get("why", "")).split()) < 10: e("choice why too thin: " + x.get("text", "")[:40])
            if p == 1:
                singles += 1
                r = next((len(x["text"]) for x in c if x.get("correct")), 0)
                w = [len(x["text"]) for x in c if not x.get("correct")]
                longest += r > max(w); shortest += r < min(w)
                if r > 25 and r > 1.35 * max(w): e("correct choice is much longer than the others")
        elif q.get("type") == "pbq":
            k = q.get("kind")
            if k == "fields":
                rows, cols = q.get("rows", []), q.get("columns", [])
                if len(rows) < 4 and len(rows) * len(cols) < 6: e("too few rows")
                notes = q.get("notes", {})
                for r in rows:
                    if len(r.get("cells", [])) != len(cols): e("cells != columns")
                    for c in r.get("cells", []):
                        if c.get("answer") not in c.get("options", []): e("answer not in options")
                        if len(set(c.get("options", []))) != len(c.get("options", [])) or len(c.get("options", [])) < 2: e("bad options")
                        if not c.get("why"): e("cell why missing")
                        for o in c.get("options", []):
                            if not notes.get(o): e(f"notes missing for: {o}")
            elif k == "order":
                st = q.get("steps", [])
                if not 4 <= len(st) <= 8 or any(not x.get("text") or not x.get("why") for x in st): e("bad steps")
            elif k == "lines":
                ln = q.get("lines", [])
                if not 6 <= len(ln) <= 14 or any(not x.get("text") or not x.get("why") for x in ln): e("bad lines")
                if sum(x.get("correct") is True for x in ln) != q.get("pick"): e("pick != correct lines")
            else: e("bad kind")
        else: e("bad type")
    if singles >= 10:
        if longest / singles > .36: err.append(f"SET: correct answer is the longest option in {longest}/{singles}; must be <=36%. Rebalance lengths.")
        if shortest / singles > .40: err.append(f"SET: correct answer is the shortest option in {shortest}/{singles}; must be <=40%.")
    print(Counter(q.get("type") for q in qs), f"longest {longest}/{singles} shortest {shortest}/{singles}")
    return err


def coverage(path, qs):
    """{ "3": [ {"concept": "...", "ids": ["p-003-01"]} ] }"""
    err, cov = [], json.loads(path.read_text())
    ids = {q["id"] for p in path.parent.glob("w?.json") for q in json.loads(p.read_text())}
    for L, items in cov.items():
        if not items: err.append(f"lesson {L}: no concepts")
        for it in items:
            if not it.get("ids") or any(x not in ids for x in it["ids"]): err.append(f"lesson {L}: uncovered: {it.get('concept')}")
    print("concepts", sum(map(len, cov.values())), "lessons", len(cov))
    return err


if __name__ == "__main__":
    p = Path(sys.argv[1]); qs = json.loads(p.read_text())
    err = check(qs)
    c = p.with_name(p.stem + ".coverage.json")
    if c.exists(): err += coverage(c, qs)
    print("\n".join(err[:80]) if err else "OK", f"({len(err)} problems, {len(qs)} questions)")
    sys.exit(bool(err))
