# 01 · Why tests sample and proofs cover

A test says: *for these inputs, the output was right.*
A proof says: *for every input that meets the contract, the output is right.*

That difference matters most where inputs are hostile. A parser tested on
100 well-formed files can still crash, hang, or leak on the 101st file an
attacker crafts. The test suite never claimed otherwise — it sampled.

## The three levels of confidence

1. **Examples** — a handful of inputs you thought of.
2. **Property tests / fuzzing** — thousands of generated inputs, including
   weird ones. Better sampling, still sampling.
3. **Proof** — a machine-checked argument that covers the whole input
   space described by the contract. This is what Anthropic's
   [Rattle](https://github.com/anthropics/rattle) is built for: functions
   carry `requires`/`ensures` contracts, and a checker verifies the code
   meets them, down to the executable bytes.

Proof does not remove trust, it moves it. Instead of trusting every line
of implementation, you trust (and must review) the contract, the checker,
and the stated assumptions. Lesson 04 is about that trust boundary.

## Worked example

```python
def transfer(balance, amount):
    return balance - amount
```

Tests: `transfer(100, 30) == 70`, `transfer(50, 50) == 0`. Both pass.
The bug `transfer(10, 50) == -40` is invisible until someone writes that
test — or until the contract `requires amount <= balance` is stated and
checked on every call, or proved for all calls.

## Exercise

A token checker passes tests for a valid token, an expired token, and a
garbage string. Name two input classes the tests may have missed that an
attacker would try.

## Answer key

Examples: a token that is valid but for a different user/audience; a
token with a tampered payload but original signature; an empty/`None`
token; a token expiring exactly at the boundary second; an oversized
token meant to exhaust memory. Any two hostile or boundary classes count.
