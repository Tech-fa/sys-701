# Generate the next SY0-701 practice exam

Use this prompt when another 90-question version is needed. The builder will not repeat a question that already shipped in a version.

## Read first

- `youtube-course/exams/bank.json`
- `youtube-course/exams/ledger.json`
- `youtube-course/exams/build_exam.py`
- The course transcripts under `youtube-course/course/` when a fact needs a check

## Goal

Add new questions to `bank.json` until this command can write the next exam:

```bash
cd youtube-course
python3 exams/build_exam.py
```

Each exam is 90 questions and uses each question id at most once across all versions.

## Mix and coverage

Every new exam must be able to fill these domain quotas from questions that are not already in `ledger.json`:

| Domain | Questions per exam | Project cap |
| --- | ---: | ---: |
| 1 General security concepts | 11 | 2 |
| 2 Threats, vulnerabilities, and mitigations | 20 | 4 |
| 3 Security architecture | 16 | 3 |
| 4 Security operations | 25 | 6 |
| 5 Security program management and oversight | 18 | 5 |

About 70 questions are `multiple_choice`. About 20 are `project`. Cover every SY0-701 objective that the bank is thin on before adding another question to an objective that already has several unused items. Objectives are the numbers on the course titles, from 1.1 through 5.6.

## Do not duplicate

Before writing a question, compare it with every existing `fact_key` and stem in `bank.json`, including questions already used in a version.

- Do not reuse a `fact_key`.
- Do not reword a question that tests the same fact. A new question needs a new fact, scenario, or decision.
- Keep `fact_key` values short, stable, and kebab-case, such as `rpo-means-data-loss-window`.
- Ids for new questions continue the series: `sy0701-mc-071`, `sy0701-pr-021`, and so on. Never reuse an id.

## Question shape

Multiple choice:

```json
{
  "id": "sy0701-mc-071",
  "type": "multiple_choice",
  "domain": "3",
  "objective": "3.4",
  "topic": "Backups",
  "fact_key": "unique-kebab-case-fact",
  "stem": "One clear scenario or question.",
  "choices": [
    {"id": "A", "text": "..."},
    {"id": "B", "text": "..."},
    {"id": "C", "text": "..."},
    {"id": "D", "text": "..."}
  ],
  "answer": "C",
  "explanation": "Why C is right, and why the closest other choice is wrong."
}
```

Project:

```json
{
  "id": "sy0701-pr-021",
  "type": "project",
  "domain": "4",
  "objective": "4.8",
  "topic": "Incident response",
  "fact_key": "unique-kebab-case-fact",
  "stem": "The scenario.",
  "task": "What the learner must produce.",
  "answer": {
    "model_answer": "A concise correct response.",
    "required_points": [
      "First grading point",
      "Second grading point",
      "Third grading point"
    ]
  },
  "explanation": "Why this response is the correct one."
}
```

Rules for both types:

- One defensible correct answer. Distractors are real exam misconceptions, not jokes.
- Spread multiple-choice answers across A, B, C, and D.
- Project answers need a `model_answer` and at least three `required_points` a grader can check.
- Write original questions. Do not copy transcript sentences, and do not reproduce official CompTIA exam items.
- Explanations are one or two sentences.

## Scope

These are study questions: name the concept, choose the control, classify the data, or decide the defensive next step.

Do not add exploit steps, payloads, attack commands, or procedures for breaking into a system. Describe an incident by its symptoms when the learner needs to identify it.

## Finish

1. Append the new objects to the array in `bank.json`.
2. Run `python3 exams/build_exam.py`.
3. Confirm `exams/versions/sy0-701-vN.json` has 90 questions, the domain counts above, and that `ledger.json` lists that version.
4. If the builder says a domain is short, add questions only for that gap and run it again. Do not loosen the builder so it can repeat questions.
