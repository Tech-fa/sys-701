#!/usr/bin/env python3
"""Build the two standalone exam pages from parts/*.json."""
import hashlib, json, random, re, sys
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("validate", ROOT / "validate.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)


def number(s):
    m = re.fullmatch(r"\D{0,2}([\d,]+(?:\.\d+)?)\D{0,12}", s)
    return float(m[1].replace(",", "")) if m else None


def arrange(qs, seed):
    """Shuffle options with the correct letter spread evenly over A-D."""
    rng, slots = random.Random(seed), []
    for q in qs:
        if q["type"] == "mc":
            c = q["choices"]; rng.shuffle(c)
            if q["pick"] == 1:
                if not slots: slots = [0, 1, 2, 3]; rng.shuffle(slots)
                right = next(x for x in c if x["correct"]); c.remove(right); c.insert(slots.pop(), right)
        elif q["kind"] == "fields":
            key = lambda o: hashlib.md5((q["id"] + o).encode()).hexdigest()
            for r in q["rows"]:
                for cell in r["cells"]:
                    o = cell["options"]
                    cell["options"] = sorted(o, key=number) if all(number(x) is not None for x in o) else sorted(o, key=key)
        elif q["kind"] == "order":
            n = len(q["steps"]); s = list(range(n))
            while sum(a == b for a, b in enumerate(s)) > n // 4: rng.shuffle(s)
            q["start"] = s
        q["h"] = hashlib.md5(json.dumps(q, sort_keys=True).encode()).hexdigest()[:8]
    return qs


def page(name, mode, title, qs):
    vids = json.loads((V.COURSE / "manifest.json").read_text())["videos"]
    used = {q["lesson"] for q in qs}
    lessons = {v["index"]: {"title": re.split(r"\s+-\s+CompTIA", v["title"])[0], "url": v["url"]} for v in vids if v["index"] in used}
    data = json.dumps({"mode": mode, "title": title, "lessons": lessons, "questions": qs}, ensure_ascii=False).replace("<", "\\u003c")
    (ROOT / name).write_text((ROOT / "template.html").read_text().replace("__TITLE__", title).replace("__DATA__", data))
    print(name, len(qs), "questions")


practice = [q for p in sorted((ROOT / "parts").glob("w?.json")) for q in json.loads(p.read_text())]
practice.sort(key=lambda q: (q["lesson"], q["id"]))
mock = json.loads((ROOT / "parts/mock.json").read_text())
err = V.check(practice) + V.check(mock)
if err: sys.exit("\n".join(err))
page("practice-exam.html", "practice", "Security+ SY0-701 practice exam", arrange(practice, 701))
page("90-minute-exam.html", "mock", "Security+ SY0-701 90-minute exam", arrange(mock, 90))
