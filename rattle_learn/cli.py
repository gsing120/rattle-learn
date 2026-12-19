"""rattle-learn command line interface."""
from __future__ import annotations

import argparse
import sys

from .quiz import load_bank, run_quiz, select_questions


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="rattle-learn", description="Contract-first thinking lessons and quiz.")
    sub = parser.add_subparsers(dest="command", required=True)
    quiz = sub.add_parser("quiz", help="Take the contract-first quiz")
    quiz.add_argument("--bank", help="Path to a questions JSON bank (default: bundled)")
    quiz.add_argument("--limit", type=int, help="Ask only this many questions")
    quiz.add_argument("--seed", type=int, help="Shuffle questions with this seed")
    args = parser.parse_args(argv)

    if args.command == "quiz":
        try:
            questions = select_questions(load_bank(args.bank), limit=args.limit, seed=args.seed)
        except (OSError, ValueError) as exc:
            print(f"rattle-learn: {exc}", file=sys.stderr)
            return 2
        run_quiz(questions)
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
