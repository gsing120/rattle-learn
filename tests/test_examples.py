"""Run the Python examples in the postconditions lesson."""

import doctest
from pathlib import Path


def load_tests(loader, tests, pattern):
    lesson = Path(__file__).resolve().parents[1] / "lessons" / "03-writing-ensures.md"
    tests.addTests(doctest.DocFileSuite(str(lesson), module_relative=False))
    return tests
