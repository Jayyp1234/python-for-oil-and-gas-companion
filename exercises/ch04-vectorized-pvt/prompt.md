A reservoir engineer needs the **oil formation volume factor** $B_o$ at
a range of reservoir pressures. Below the bubble point, $B_o$ rises as
pressure drops because gas comes out of solution and the remaining oil
expands. Above the bubble point, the oil is undersaturated and $B_o$
stays roughly constant.

A simplified correlation:

$$
B_o =
\begin{cases}
1.0 + 0.00012 \times (P_b - P) & \text{if } P \le P_b \\
1.0                            & \text{if } P > P_b
\end{cases}
$$

Use **vectorised NumPy** (no Python `for` loops) to compute $B_o$ at
every pressure in one expression.

Given:

```python
pressures = np.array([1500, 2000, 2500, 3000, 3500])
P_b = 2500
```

Store the result as a NumPy array `bo` with the same shape as `pressures`.
