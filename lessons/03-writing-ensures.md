# 03 · Writing `ensures`

`ensures` is the postcondition: what the function guarantees when it
returns, assuming `requires` held on entry.

Good postconditions are:

- **Strong enough to be useful** — `ensures result == balance - amount`
  beats `ensures result is not None`, which says almost nothing.
- **Complete about side effects** — if the function also writes a ledger
  entry, sends an email, or mutates state, the contract should say so.
  Unstated side effects are where surprises live.
- **Honest about failure** — if the function can reject, say exactly when:
  "returns an error if and only if the signature is invalid".

## Trivially-true ensures

`ensures { true }` and `ensures result is not None` are the contract
equivalent of a test that asserts nothing. They compile, they pass, and
they protect nobody. When reviewing a contract, ask: *could a broken
implementation still satisfy this?* If yes, strengthen it.

## Exercise

Strengthen this contract for a password-reset token issuer:

```
ensures { result is not None }
```

## Answer key

Something like: the token is bound to exactly this user, expires at most
30 minutes from issue, is single-use, and is unpredictable (drawn from a
CSPRNG with at least 128 bits of entropy). Each clause rules out a real
broken implementation the original allowed.
