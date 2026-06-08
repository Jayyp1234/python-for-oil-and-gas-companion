## Exercise 20.3: Tune the Alarm
The alert thresholds (2 days stale, 10%/mo decline, 85% uptime) decide how many trucks roll. Sweep the decline threshold from 5% to 25% and report how many wells it flags at each setting. Find the threshold that flags exactly the wells with a *real* problem (not normal decline noise), and explain the cost of setting it too low (false alarms) versus too high (a watering-out well missed for a month).

---

The staleness alarm decides how many wells land on the morning triage list. Set
it too tight and a one-day telemetry lag pages someone; set it too loose and a
genuinely dead feed goes unnoticed. This exercise sweeps the threshold and
counts the cost.

The verified engine (`make_field`, `well_kpis`) is embedded under a
**do-not-edit** banner. Write **one function**:

```python
def sweep_stale(kpis, thresholds=(0, 1, 2, 3)):
    """How many wells the staleness alarm flags at each threshold.
    A well is flagged when days_stale > threshold. Returns {threshold: count}."""
```

**Exact procedure:** for each `t` in `thresholds`, count the wells with
`days_stale > t`; return a dict `{int(t): int(count)}`.

At module level: `FIELD = make_field()`, `KPIS = well_kpis(FIELD)`,
`sweep = sweep_stale(KPIS)`.

Expose: `sweep_stale`, `sweep`.

> **Think about it:** at a threshold of 0 days the alarm flags **4** of 6 wells --
> but three of those merely reported a day late, which is normal telemetry lag, not
> a problem. At 2 days it flags exactly **one**: OD-001, whose feed has genuinely
> gone quiet for three days. The jump from 4 to 1 is the cost of a too-tight
> threshold: three false alarms every morning until the foreman stops trusting the
> screen. What is the cost of setting it the other way, at 5 days?
