# Hints

## Hint 1

`np.arange(0, 37)` gives months 0 through 36 inclusive. `np.exp` is
element-wise, so `qi * np.exp(-Di * t)` produces the whole rate vector
in one expression: three lines, no loops.

## Hint 2

`fig, axes = plt.subplots(1, 2, figsize=(14, 5))` creates two side-by-side
panels. `axes[0]` is the left panel; `axes[1]` is the right panel.

## Hint 3

Loop over both axes to plot the three wells the same way on each:
```python
for ax in axes:
    ax.plot(t, q_gentle, label="Gentle")
    ax.plot(t, q_moderate, label="Moderate")
    ax.plot(t, q_aggressive, label="Aggressive")
    ax.set_xlabel("Month"); ax.set_ylabel("Oil rate (bbl/day)")
    ax.legend()
```
Then `axes[1].set_yscale("log")` to flip just the right panel to log.
