# Contributing

Good first contributions:

- A new quiz question for an existing lesson (add to
  `rattle_learn/data/questions.json`, keep the explanation one or two
  sentences, exactly one defensible answer).
- A sharper exercise or answer key for a lesson.
- A new lesson following the same shape: idea, worked example, exercise,
  answer key. Keep it short enough to read in five minutes.

Rules: no claim that anything here is proved or production-safe; Rattle
is a research preview and lessons must say so where relevant. One change
per PR, tests must pass (`python3 -m unittest discover -s tests`).
