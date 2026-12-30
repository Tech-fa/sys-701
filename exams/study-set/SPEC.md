# Question spec: Security+ SY0-701 study set

Source: `../../course/NNN - .../transcript.txt` (timestamped transcripts, 121 lessons, lesson 1 is only exam advice).
Original questions only. Do not copy transcript sentences or real CompTIA items. Do not open or reuse `../bank.json`:
its wrong options are throwaways, which is what this set must fix.

## File format
A JSON array per part. Every question has:

- `id`: practice `p-LLL-NN` (LLL = lesson, NN = running number); mock `m-NNN`
- `type`: `mc` or `pbq`
- `lesson`: lesson number (int); `at`: "MM:SS", a timestamp in that transcript where the idea is taught
- `objective`: e.g. "1.2" (last part of the lesson folder name); `topic`: short label
- `stem`: scenario and question
- `exhibits` (optional): `[{"title": "...", "text": "monospace text, \n for lines"}]` for logs, configs, tables
- `takeaway`: 1-2 sentences: the rule or clue that decides this question
- `terms`: `[{"term": "...", "def": "..."}]`: 1-5 plain-language definitions of acronyms/terms in the question that the option notes do not already define

`mc` adds:
- `pick`: 1, or 2 for "Choose TWO" (say so in the stem)
- `choices`: exactly 4 (5 when pick is 2), each `{"text", "correct": true|false, "why"}`
  - `why` for EVERY option, 1-3 sentences: what that thing is, then why it does or does not fit THIS scenario.
    For a wrong option also say when it would be right. A learner should be able to learn the term from it.

`pbq` adds `kind`, one of:
- `fields`: a grid of dropdowns, for matching, firewall rules, configuration, calculations, log triage.
  `columns`: ["Attack", "Mitigation"], `rows`: [{"label": "...", "cells": [{"options": [...], "answer": "...", "why": "..."}]}] (one cell per column),
  `notes`: {"every distinct option string": "what it is / when it applies"} covering all options used
- `order`: `steps`: [{"text", "why"}] listed in the correct order (4-8, order must be unambiguous)
- `lines`: click the relevant lines in a log/config. `pick`: how many, `lines`: [{"text", "correct", "why"}] (6-14 lines)
A PBQ must need work: 4+ rows, plausible distractor options, ideally an exhibit to interpret.

## Quality bar (this is the point of the project)
1. Exactly one defensible answer. If an expert could argue for another option, add a deciding constraint to the stem or change the option.
   When several options would help, the stem must contain the fact that makes one BEST / FIRST / MOST likely.
2. Wrong options must be tempting: real terms, same category as the answer, something a half-prepared student would pick for a reason.
   Never jokes, absurd actions, "do nothing", invented terms, or options from an unrelated topic.
3. Do not leak the answer: options have similar length, grammar and specificity. No absolute words only in wrong options.
   No keyword from the stem repeated only in the right option. Do not put the justification in the option text ("X, because...").
4. Prefer scenario/application (identify from symptoms, choose between close controls, read a log, compute ALE) over "what does X stand for".
   Plain recall is acceptable only for facts that need it (ports, RAID/protocol facts), and still with close options.
5. Stem is concise (normally 2-4 sentences), realistic, no trick wording, no gratuitous story. Vary names, industries and phrasing.
6. Choices are shuffled when built. Never write "option B", "all of the above", "both A and C", "the first option".
7. If the transcript has an auto-caption error or conflicts with accepted SY0-701 knowledge, use the accurate fact.
8. Study questions only: symptoms, logs, controls. No working attack procedures.
9. Plain, direct English in explanations.

## Validate
`python3 -I validate.py parts/X.json` must print OK. Fix problems by improving the question, not by padding text.
