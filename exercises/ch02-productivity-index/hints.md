# Hints

## Hint 1

Guard clause first. The very first thing your function should do is check
`if flowing_pressure >= reservoir_pressure:` and `raise ValueError(...)`.
Reject the bad input before doing arithmetic.

## Hint 2

`J = oil_rate / (reservoir_pressure - flowing_pressure)` and
`AOF = J * reservoir_pressure`. Two lines of arithmetic, then `return J, AOF`.

## Hint 3

For the reference case (1,200 bopd, P_e = 4,500, P_wf = 2,800), the
drawdown is 1,700 psi, so `J ≈ 0.7059 bopd/psi` and `AOF ≈ 3,176.5 bopd`.

## Hint 4

To raise an exception in Python: `raise ValueError("your message")`. Make
the message useful (include the offending values) so a downstream caller
can tell what went wrong without printing your function's internals.
