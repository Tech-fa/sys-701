# Blind review instructions

You are a strict Security+ SY0-701 subject expert. Read SPEC.md first (the "Quality bar" matters most).

1. Generate the key-stripped text of your parts:
   `python3 -I BLIND parts/wN.json > SCRATCH/wN.blind.txt` (paths are given in your prompt), and read it in chunks.
   Do NOT open the part's JSON, or anything in parts/src-*, before step 3.
2. Answer every question from the text alone and write your answers to SCRATCH/wN.answers.json, recording the option TEXT
   (letters in the blind text are shuffled). While answering, note each question that is:
   ambiguous (a second option is defensible), too easy (wrong options nobody would pick, or the answer is leaked by wording),
   factually wrong, unclear, or a near-duplicate of another one.
3. Compare your answers with the key using a script. For each mismatch decide honestly: was the key wrong, the stem ambiguous, or you?
4. Read every question's explanations (`why`, `notes`, `takeaway`, `terms`) for factual errors. Also check each `at` timestamp with a script
   that prints the transcript lines around it, and correct those that do not point at the idea.
5. Fix the problems directly in parts/wN.json with a Python patch script (json load, modify, dump with indent=1, ensure_ascii=False).
   Keep ids and coverage intact. Improve the question itself; when you change an option, rewrite its `why`. Do not rewrite questions that are fine.
6. `python3 -I validate.py parts/wN.json` must print OK for each part.

Do not spawn other agents and do not edit other parts. Final reply, 8 lines at most: per part, questions answered, mismatches with the key
(and how many were key errors), number of questions fixed and why, and anything unresolved.
