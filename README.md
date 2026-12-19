# rattle-learn

Contract-first thinking in six short lessons, plus a quiz. Inspired by
[Anthropic's Rattle](https://github.com/anthropics/rattle), the language
where functions carry `requires`/`ensures` contracts and a checker proves
the code meets them. Rattle is a research preview, not maintained and not
security audited; these lessons teach the thinking, which transfers to
any language and to briefing AI agents today.

Not affiliated with Anthropic.

## Learning path

1. [Why tests sample and proofs cover](lessons/01-why-tests-sample-and-proofs-cover.md)
2. [Writing `requires`](lessons/02-writing-requires.md)
3. [Writing `ensures`](lessons/03-writing-ensures.md)
4. [Assumptions and threat models](lessons/04-assumptions-and-threat-models.md)
5. [Contracts for parsers and auth](lessons/05-contracts-for-parsers-and-auth.md)
6. [Briefing an AI agent contract-first](lessons/06-briefing-an-ai-agent-contract-first.md)

Each lesson ends with a tiny exercise and an answer key. Read one, do the
exercise before opening the key.

## Quiz

```sh
pip install .
rattle-learn quiz              # all 18 questions
rattle-learn quiz --limit 5 --seed 42
```

Or without installing: `python3 -m rattle_learn quiz`.
Every answer is scored and explained. Dependency-free Python 3.10+.

## Where to go next

- [anthropics/rattle](https://github.com/anthropics/rattle): the language,
  its official agent skills, guide and threat model.
- [rattle-kit](https://github.com/gsing120/rattle-kit): scaffold a
  contract-first Rattle project with security contract templates.
- [rattle-ensures](https://github.com/gsing120/rattle-ensures):
  requires/ensures contracts for Python today.
- [rattle-gate](https://github.com/gsing120/rattle-gate): CI gate for
  security-sensitive PRs.

## Honest limits

Lessons and a quiz build judgement, not proof. Nothing here verifies
code. For that, use Rattle itself, property tests, and fuzzing, and keep
the assumptions list honest.
