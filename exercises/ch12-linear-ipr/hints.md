# Hints

## Hint 1

The whole exercise rides on one relation from the chapter:
`qo = J * (Pe - Pwf)`. The drawdown `(Pe - Pwf)` is how hard you pull the
reservoir; multiply it by the productivity index `J` to get the rate. Inside
`linear_ipr`, first turn `Pwf_array` into a float numpy array so the math is
element-wise:
```python
Pwf = np.asarray(Pwf_array, dtype=float)
return J * (Pe - Pwf)
```

## Hint 2

The driver evaluates the IPR at three flowing pressures and reads off the
rates. Build the test array, call your function, then index it:
```python
PWF_TEST = np.array([2000.0, 1000.0, 0.0])
q_test = linear_ipr(PE, J, PWF_TEST)
q_at_2000 = float(q_test[0])
q_at_1000 = float(q_test[1])
q_at_zero = float(q_test[2])
```
Wrap each one in `float(...)` so the tests read plain Python floats.

## Hint 3

The absolute open flow is simply the rate when `Pwf = 0`, the last element of
`q_test`:
```python
aof = float(q_at_zero)   # = J * PE
```
Sanity-check the numbers with `J = 12` and `PE = 3800`:
`q_at_2000 = 21,600`, `q_at_1000 = 33,600`, `q_at_zero = aof = 45,600`
STB/day. They should fall on a straight line whose slope is exactly `J = 12`
STB/day per psi of drawdown. If you returned a single hardcoded number, the
hidden tests' fresh-input recompute and the constant-slope check will catch it.
