# Hints

## Hint 1

There are two curves and one operating point. The bean's **capacity** is
`q_choke(d, p_down)`: how much it can pass for a given diameter and downstream
pressure. The reservoir's **supply** is `q_ipr(p_down) = J_IPR * (P_RES - p_down)`.
The well rate is whichever is the binding constraint. To maximize the rate you
want the most drawdown you are allowed, which means pulling the downstream
pressure all the way down to its floor `p_down_min`. That fixes the optimal rate:
```python
q_opt = q_ipr(p_down_min)
```

## Hint 2

Now find the bean that just delivers that rate. You want the **smallest** `d`
whose capacity meets `q_opt` (equivalently, the `d` where capacity equals demand):
```python
f = lambda d: q_choke(d, p_down_min) - q_opt
d_opt = brentq(f, 0.05, 5.0)   # scipy.optimize.brentq
```
`q_choke` rises monotonically with `d`, so the bracket `[0.05, 5.0]` straddles a
single sign change and `brentq` lands on it. Return `(d_opt, q_opt)` in that order.

## Hint 3

Then call it once at the separator floor and unpack:
```python
d_opt, q_opt = optimize_choke(P_DOWN_MIN)
```
Sanity check: `q_opt` should be `2 * (1500 - 100) = 2800` STB/d, and `d_opt`
about `0.364` in (~23/64"). Opening the bean wider than `d_opt` does **not** raise
the rate (the IPR caps it at 2800), which is exactly why the *smallest* bean that
meets the rate is the right answer, not the biggest one you could fit.
