# 06 · Briefing an AI agent contract-first

When an AI writes the code, review is the bottleneck. Contracts flip the
workflow: the human approves *what correct means*, the agent produces
code (and, where possible, proof or tests) that meets it.

## The brief

> Work contract-first. Before writing code, write the `requires` and
> `ensures` for each function in plain English and get my approval,
> because the contract is the part I am trusting. Never weaken a
> contract to make a test or proof pass without flagging it. State every
> assumption about the environment explicitly. If a guarantee cannot be
> proved, say so and cover it with tests instead.

For Rattle specifically, add: read the official `skills/rattle` and
`skills/antt` skills in [anthropics/rattle](https://github.com/anthropics/rattle)
first, because Rattle is not Rust and AnTT is not Lean or Agda. The
[rattle-kit](https://github.com/gsing120/rattle-kit) scaffold bakes this
brief into `AGENTS.md`/`CLAUDE.md` for you.

## Review checklist for agent output

1. Did the contract change during the task? Why?
2. Could a broken implementation satisfy this `ensures`?
3. Are assumptions listed, including what is *not* covered?
4. Are failure cases specified, or only the happy path?
5. Is there evidence — proof, property tests, fuzzing — or only examples?

## Exercise

An agent returns a working password-reset flow and says "all tests
pass". Write the three questions you ask before merging.

## Answer key

Any three from the checklist applied concretely, e.g.: What contract did
you implement for token expiry and single-use? Did you weaken any
requirement to get tests green? What assumptions (clock, email delivery,
rate limiting) does this rely on, and where are they written? What
hostile inputs did you test beyond the happy path?
