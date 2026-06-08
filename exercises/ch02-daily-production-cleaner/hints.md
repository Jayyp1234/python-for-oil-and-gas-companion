# Hints

## Hint 1

`parse_record` is a small function with three failure modes. Wrap the
parsing logic in a `try / except (IndexError, ValueError):` block, return
`None` from the `except`. After the parse succeeds, do one extra check
(`if oil_bopd < 0: return None`) for the negative-rate case.

## Hint 2

Use `record.split(",")` to break the line on commas, then `.strip()` each
field to remove whitespace. `float(parts[i].strip())` does both the
parse and the validation in one step: `float("N/A")` raises `ValueError`,
which your `except` catches.

## Hint 3

For `summarise`, build a dict-of-lists keyed by well name as you walk
the records. Use `dict.setdefault(well, []).append(oil)` to avoid an
explicit "is the well already there?" check.

## Hint 4

Python dict-comprehension at the end gives you the per-well summary in
one expression:

```python
return {
    well: {
        "n_records": len(rates),
        "mean_oil":  sum(rates) / len(rates),
        "total_oil": sum(rates),
    }
    for well, rates in by_well.items()
}
```

Wells that never had a valid record are simply absent from `by_well`, so
they're naturally absent from the result; no explicit "skip empty" needed.
