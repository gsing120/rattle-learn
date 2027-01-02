import unittest

from rattle_learn.quiz import grade, load_bank, run_quiz, select_questions, validate_bank

BANK = [
    {"question": "Q1?", "choices": ["a", "b"], "answer": 1, "explanation": "because b"},
    {"question": "Q2?", "choices": ["a", "b", "c"], "answer": 0, "explanation": "because a"},
]


class TestBank(unittest.TestCase):
    def test_bundled_bank_loads_and_covers_six_lessons(self):
        qs = load_bank()
        self.assertGreaterEqual(len(qs), 18)
        self.assertEqual({q["lesson"] for q in qs}, {"01", "02", "03", "04", "05", "06"})

    def test_validate_rejects_bad_bank(self):
        with self.assertRaises(ValueError):
            validate_bank({"questions": []})
        with self.assertRaises(ValueError):
            validate_bank({"questions": [{"question": "x", "choices": ["a"], "answer": 0, "explanation": "y"}]})
        with self.assertRaises(ValueError):
            validate_bank({"questions": [{"question": "x", "choices": ["a", "b"], "answer": 5, "explanation": "y"}]})

    def test_validate_rejects_boolean_answers(self):
        for answer in (True, False):
            with self.assertRaises(ValueError):
                validate_bank({"questions": [dict(BANK[0], answer=answer)]})


class TestSelectAndGrade(unittest.TestCase):
    def test_limit_and_seed_deterministic(self):
        qs = load_bank()
        a = select_questions(qs, limit=5, seed=42)
        b = select_questions(qs, limit=5, seed=42)
        self.assertEqual(len(a), 5)
        self.assertEqual(a, b)

    def test_limit_must_be_positive(self):
        with self.assertRaises(ValueError):
            select_questions(BANK, limit=0)

    def test_grade(self):
        self.assertTrue(grade(BANK[0], 1))
        self.assertFalse(grade(BANK[0], 0))


class TestRunQuiz(unittest.TestCase):
    def run_with(self, answers):
        it = iter(answers)
        out = []
        result = run_quiz(BANK, input_fn=lambda prompt="": next(it), output_fn=out.append)
        return result, "\n".join(out)

    def test_perfect_score(self):
        result, out = self.run_with(["2", "1"])
        self.assertEqual(result, {"correct": 2, "total": 2, "percent": 100})
        self.assertIn("because b", out)

    def test_wrong_and_invalid_then_valid(self):
        result, out = self.run_with(["9", "1", "3"])  # invalid reprompt, then two wrong
        self.assertEqual(result["correct"], 0)
        self.assertIn("Not quite", out)

    def test_eof_counts_wrong_not_hang(self):
        def eof(prompt=""):
            raise EOFError
        result = run_quiz(BANK, input_fn=eof, output_fn=lambda s: None)
        self.assertEqual(result["correct"], 0)


if __name__ == "__main__":
    unittest.main()
