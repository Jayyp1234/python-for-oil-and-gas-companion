Every morning, the field office emails a CSV-style dump of the previous
day's production. Some lines are clean. Some are missing fields. Some have
a typo where the oil rate should be. A real surveillance pipeline never
crashes on the bad records. It parses what it can, **logs what it can't**,
and produces a per-well summary the morning meeting can act on.

You have **15 daily records covering 5 wells** (`OD-001` through `OD-005`)
in this format:

```
"well_name, date, oil_bopd, water_bwpd"
```

Some records are clean; some are missing the water rate; some have
non-numeric values where the oil rate should be.

Build the pipeline in three layers:

### 1. `parse_record(record: str) -> dict | None`

Parse a single comma-separated record string into a dict with keys
`well`, `date`, `oil_bopd`, `water_bwpd`. **Return `None`** on any of:

- The record has fewer than 4 fields (`IndexError`).
- `oil_bopd` or `water_bwpd` cannot be converted to float (`ValueError`).
- `oil_bopd` is negative (sensor error, non-physical).

Catch the exceptions; do *not* crash the caller.

### 2. `summarise(records: list[str]) -> dict`

Apply `parse_record` to every record. Return a dict mapping each well
name to a dict with these keys:

- `n_records`: number of *valid* parsed records for that well
- `mean_oil`: the arithmetic mean of `oil_bopd` across those records
- `total_oil`: the sum of `oil_bopd` across those records

Wells with **zero valid records** must be **omitted** from the result
dict. (No NaN, no zero; just leave the key out.)

### 3. Run the pipeline on the data below

The 15 records in the FIXTURES list. Compute the summary into a variable
called `report` and verify it has the right shape.

> **Think about it:** in the real surveillance pipeline, what *additional*
> outputs would the morning meeting want? What would you log at WARNING
> level vs. ERROR level when records fail to parse?
