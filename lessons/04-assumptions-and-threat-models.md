# 04 · Assumptions and threat models

Every proof ends somewhere. Rattle's proofs end at a formal model of the
x86 processor and Linux; the match between model and real hardware is
tested, not proved. That is not a flaw unique to Rattle — it is how all
verification works. The discipline is to **write the assumptions down**.

An assumptions section should name:

- **Trusted components** — compiler, checker, libraries taken on faith,
  the OS, the hardware.
- **Environment guarantees** — clock behaviour, no debugger attached,
  nobody writing to the process memory, inputs arriving through the
  stated channel only.
- **Out of scope** — side channels and timing, social engineering,
  compromised dependencies, physical access. Rattle today cannot prove
  constant-time behaviour; a contract that silently implies it is a lie.

## Why this is a security skill

Most real breaches of "verified" or "audited" systems exploit the gap
between what was proved and what people assumed was proved. The
assumptions list is where that gap is made visible and reviewable.
Rattle ships a [threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md)
doing exactly this, including known holes. Copy that honesty.

## Exercise

Your team proves a signature-verification function correct. List three
assumptions the proof does **not** cover that could still break security
in production.

## Answer key

Examples: the private key was generated with good randomness and stored
safely; verification timing does not leak through a side channel; the
caller actually checks the boolean result; the signed bytes are the
canonical form both sides agree on; the library/compiler/hardware behave
as modelled. Any three genuine out-of-proof risks count.
