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

## Worked example: splitting a bill in cents

Split 1,001 cents among three people. Rounding each share down to 333
loses two cents. Giving one person all 1,001 cents preserves the total
but hardly counts as an even split. Which promises rule out both bugs?

- `requires`: the total is a non-negative integer number of cents and the
  number of people is a positive integer.
- `ensures`: each person gets an integer share in cents, the shares add up to the
  total, and the largest and smallest shares differ by at most one cent.

The contract still lets us choose who gets the extra cents. Here the
first people in line get one each. In Python, `divmod` gives us the base
share and the number of cents left over:

    >>> def split(total, people):
    ...     base, extra = divmod(total, people)
    ...     return [base + 1] * extra + [base] * (people - extra)
    >>> shares = split(1001, 3)
    >>> shares
    [334, 334, 333]
    >>> len(shares), sum(shares), max(shares) - min(shares)
    (3, 1001, 1)

Try a total smaller than the group size. Can we promise that everyone
gets at least one cent?

    >>> split(2, 4)
    [1, 1, 0, 0]

No. Zero is a valid share here. If everyone must get at least one cent,
the caller must also guarantee `total >= people`. These examples check
particular inputs, not every possible split.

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
