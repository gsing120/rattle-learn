# 02 · Writing `requires`

`requires` is the precondition: what the caller must guarantee before the
function runs. It is a promise the function is allowed to rely on.

Good preconditions are:

- **Checkable** — `amount > 0`, not "amount is reasonable".
- **Minimal** — demand only what the implementation truly needs. Every
  extra requirement is a burden pushed onto every caller.
- **About inputs and state**, not about the result. Results belong in
  `ensures` (lesson 03).

```rattle
pub fn at(&self, index: usize) -> &T
    requires { index < length self.now }
```

Because the caller proves the index is in bounds, the accessor needs no
runtime bounds check. The check moved from run time to contract time.

## The failure mode to avoid

Weakening a precondition to make a proof or test pass. If
`requires amount <= balance` becomes `requires amount >= 0`, the code got
easier to verify and the guarantee got worse. Contract changes are
security changes; they deserve the same review as code changes.

## Exercise

Write `requires` clauses for `withdraw(balance, amount)` in a banking
app. The function debits an account and returns the new balance.

## Answer key

A solid set: `amount > 0`, `amount <= balance`, and the account is open /
not frozen if that state exists in your model. `balance >= 0` on entry is
also reasonable if negative balances should be impossible. "Amount is not
too large" is not checkable and does not count.
