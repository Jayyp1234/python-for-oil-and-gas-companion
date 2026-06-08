## Exercise 21.1: Catch the Unit Mix-up
A common silent error is a density curve sent in kg/m³ (≈2350) instead of g/cm³ (≈2.35). It is numeric and not a null, so the range check `[1.5, 3.1]` already rejects it, but the error message just says "out of range." Extend `predict_payload` so that when `RHOB` is between 1500 and 3100 it returns a *specific* error naming the likely g/cm³↔kg/m³ unit mix-up. Show it fires on `RHOB = 2350` and not on a genuine out-of-range value like `RHOB = 5.0`. Why is a specific error worth more than a generic one to the engineer at 2 a.m.?

---

A deployed model's most valuable line of defence is the validator at the
boundary. This exercise hardens it against a silent, common error: a density
curve sent in **kg/m³** (≈2350) instead of **g/cm³** (≈2.35). The plain range
check `[1.5, 3.1]` already rejects it -- but only with a generic "out of range"
message. At 2 a.m. the engineer needs to be *told* it is a unit mix-up.

The contract (`CURVES`, `RANGES`) is embedded under a **do-not-edit** banner.
Write **one function**:

```python
def validate_payload(payload):
    """Return a list of error strings for an untrusted log payload (empty if clean)."""
```

**Exact procedure**, per curve in `CURVES`, append an error and move on when:

1. the curve is missing,
2. its value is non-numeric (a bool counts as non-numeric),
3. it is the null sentinel `-999` or `-999.25`,
4. **the unit-mix-up rule:** if the curve is `RHOB` and its value is between 1500
   and 3100, append a message that contains the substring `"unit"` (the likely
   g/cm³ ↔ kg/m³ mix-up),
5. otherwise it is outside `RANGES[curve]` (the generic out-of-range case).

Expose: `validate_payload`.

> **Think about it:** `RHOB = 2350` should produce the *specific* unit message,
> while `RHOB = 5.0` should produce only the generic out-of-range one -- both are
> rejected, but only one tells the engineer what actually went wrong. Why is a
> specific diagnosis worth more than a correct rejection?
