# Hints

## Hint 1

`fig, axes = plt.subplots(2, 2, figsize=(14, 9))` gives you a 2-D
array of axes. Index them as `axes[0, 0]`, `axes[0, 1]`, etc.

## Hint 2

Dual y-axis (Panel 1):
```python
ax = axes[0, 0]
ax.plot(t, oil_rate, color="C2", label="Oil")
twin = ax.twinx()
twin.plot(t, water_rate, color="C0", label="Water")
```
`twinx()` shares the x-axis with `ax` but adds a second y-axis on the
right. Put oil on the left axis and water on the right.

## Hint 3

For Panel 2, after plotting water cut, call
`ax.axhline(0.90, color="black", linestyle="--", label="Economic limit")`.

## Hint 4

Cumulatives in Panel 3: `np.cumsum(rate * 30)` converts a daily-rate
series (sampled monthly) into cumulative barrels by approximating
30 days/month. Plot `cum_water_inj` on x and `cum_oil` on y.

## Hint 5

Don't forget `fig.suptitle("Waterflood Surveillance Dashboard")`.
The grader looks for the figure-level title.
