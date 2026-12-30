"""Builders for practice-exam question records."""


def mc(obj, topic, key, ans, stem, choices, why):
    if len(choices) != 4 or ans not in "ABCD":
        raise ValueError(key)
    return {
        "type": "multiple_choice",
        "domain": obj.split(".", 1)[0],
        "objective": obj,
        "topic": topic,
        "fact_key": key,
        "stem": stem,
        "choices": [{"id": letter, "text": text} for letter, text in zip("ABCD", choices)],
        "answer": ans,
        "explanation": why,
    }


def project(obj, topic, key, stem, task, model, points, why):
    if len(points) < 3:
        raise ValueError(key)
    return {
        "type": "project",
        "domain": obj.split(".", 1)[0],
        "objective": obj,
        "topic": topic,
        "fact_key": key,
        "stem": stem,
        "task": task,
        "answer": {"model_answer": model, "required_points": points},
        "explanation": why,
    }
