# 05 · Contracts for parsers and auth

Two boundaries deserve contracts first, because untrusted input crosses
them: **parsers** and **auth checks**.

## Parser contract skeleton

- **Totality** — every byte string either parses or is rejected; never a
  crash, hang, or unbounded memory use. State the bounds: maximum input
  size, maximum decompressed size, maximum nesting depth.
- **Twin agreement** — the fast implementation agrees with a slow,
  obviously-correct reference spec on every input. This is how Rattle's
  verified zlib is stated: three implementations, one 500-line spec.
- **Rejection is safe** — malformed input produces an error, not a
  partially-initialised object someone might use anyway.

## Auth contract skeleton

- **Soundness first** — accept only if the credential is genuinely valid
  for this user, this audience, and this moment. Completeness (never
  rejecting a valid login) matters less than never accepting a bad one.
- **Canonical bytes** — state exactly which bytes are signed/compared.
  Ambiguity here is a classic bypass.
- **Boundary stated** — expiry comparison (`now < exp` vs `now <= exp`)
  written down, not left to whichever the code happens to do.
- **Constant-time honesty** — if timing resistance is not proved or
  tested, say so in assumptions instead of implying it.

## Exercise

Write the `ensures` for `parse_amount(text) -> int` used on payment
amounts typed by users, where amounts are whole cents.

## Answer key

Something like: on success the result is a non-negative integer equal to
the decimal value of `text`; on any input that is not a plain non-negative
decimal (signs, exponents, whitespace tricks, overflow beyond a stated
maximum) it returns an error and no value. Bonus: a stated maximum, so
`99999999999999999999` cannot overflow downstream arithmetic.
