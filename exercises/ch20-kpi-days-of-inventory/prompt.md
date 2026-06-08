## Exercise 20.1: A KPI That Changes the Call
Add a fifth KPI to `well_kpis`: **days of inventory**, at the current producing rate and a given economic limit, how many days until the well drops below it (project the recent 30-day decline forward). Which well in the field is closest to its economic limit, and is it the same well the decline alert already flags? When would days-of-inventory flag a well that the 30-day-decline threshold misses?

---

The surveillance scorecard already reports each well's 30-day decline. This
exercise adds the KPI that turns a decline *rate* into a *deadline*: **days of
inventory** -- how many days until the well's producing rate falls to the
economic limit, if its current decline continues.

The verified field engine (`make_field`, `well_kpis`) is embedded under a
**do-not-edit** banner. Write **two functions**:

```python
def days_of_inventory(kpis, econ=50.0):
    """Days until each well hits the economic limit, projecting its 30-day decline
    forward (exponential). Returns {well: days}; flat/growing wells -> 99999."""

def closest_to_econ(kpis, econ=50.0):
    """The well with the FEWEST days of inventory."""
```

**Exact procedure:** for each well let `d = decline_30d_pct / 100`. If `d <= 0`
(flat or growing) or `last_rate <= econ`, set days to `99999`. Otherwise the
rate after `t` months is `last_rate * (1 - d)**t`; solve for the `t` where it
equals `econ` -- `t = log(econ / last_rate) / log(1 - d)` -- and return
`int(round(t * 30))`. `closest_to_econ` returns `min(inventory, key=inventory.get)`.

Expose: `days_of_inventory`, `closest_to_econ`, `inventory = days_of_inventory(KPIS)`, `closest = closest_to_econ(KPIS)`.

> **Think about it:** the well closest to its economic limit is OD-003 -- the same
> well the steep-decline alert already flags, because a 27%/month decline burns
> through inventory fast. When would days-of-inventory flag a well that the
> decline-percentage threshold misses (hint: a well already producing near the
> limit, declining slowly)?
