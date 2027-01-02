"""Quiz logic for rattle-learn. Pure functions plus a thin runner."""
from __future__ import annotations

import json
import random
from pathlib import Path


def default_bank_path() -> Path:
    return Path(__file__).parent / "data" / "questions.json"


def validate_bank(data) -> list[dict]:
    if not isinstance(data, dict) or not isinstance(data.get("questions"), list):
        raise ValueError("bank must be an object with a 'questions' list")
    questions = data["questions"]
    if not questions:
        raise ValueError("bank has no questions")
    for i, q in enumerate(questions):
        if not isinstance(q, dict):
            raise ValueError(f"question {i} is not an object")
        for field in ("question", "choices", "answer", "explanation"):
            if field not in q:
                raise ValueError(f"question {i} missing '{field}'")
        if not isinstance(q["choices"], list) or len(q["choices"]) < 2:
            raise ValueError(f"question {i} needs at least 2 choices")
        if isinstance(q["answer"], bool):
            raise ValueError(f"question {i} answer must be an integer index")
        if not isinstance(q["answer"], int) or not 0 <= q["answer"] < len(q["choices"]):
            raise ValueError(f"question {i} answer index out of range")
    return questions


def load_bank(path=None) -> list[dict]:
    p = Path(path) if path else default_bank_path()
    return validate_bank(json.loads(p.read_text(encoding="utf-8")))


def select_questions(questions, limit=None, seed=None):
    qs = list(questions)
    if seed is not None:
        random.Random(seed).shuffle(qs)
    if limit is not None:
        if limit < 1:
            raise ValueError("limit must be at least 1")
        qs = qs[:limit]
    return qs


def grade(question, choice_index) -> bool:
    return choice_index == question["answer"]


def run_quiz(questions, input_fn=input, output_fn=print) -> dict:
    """Ask each question, score, explain. Returns {correct, total, percent}."""
    correct = 0
    for n, q in enumerate(questions, 1):
        output_fn(f"\nQ{n}. {q['question']}")
        for i, choice in enumerate(q["choices"], 1):
            output_fn(f"  {i}. {choice}")
        picked = None
        while picked is None:
            try:
                raw = input_fn("Your answer (number): ").strip()
            except EOFError:
                raw = ""
            if raw.isdigit() and 1 <= int(raw) <= len(q["choices"]):
                picked = int(raw) - 1
            elif raw == "":
                picked = -1  # skipped / EOF counts as wrong, never loops forever
            else:
                output_fn(f"Enter a number 1-{len(q['choices'])}.")
        if grade(q, picked):
            correct += 1
            output_fn("Correct.")
        else:
            output_fn(f"Not quite. Answer: {q['choices'][q['answer']]}")
        output_fn(q["explanation"])
    total = len(questions)
    percent = round(100 * correct / total) if total else 0
    output_fn(f"\nScore: {correct}/{total} ({percent}%)")
    return {"correct": correct, "total": total, "percent": percent}
