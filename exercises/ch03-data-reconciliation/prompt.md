Two departments hand you two lists of well identifiers, one from the
drilling database, one from the production database. They almost never
match, and finding the discrepancies is a daily data-engineering task.

You are given:

```python
drilled  = {"OD-001", "OD-002", "OD-003", "OD-004", "OD-005",
            "OD-006", "OD-007", "OD-008", "OD-009", "OD-010"}
produced = {"OD-001", "OD-003", "OD-005", "OD-007", "OD-008",
            "OD-009", "OD-011", "OD-012"}
```

Using **set operations**, compute these four variables:

- `both`: wells present in both databases
- `drilled_only`: drilled but never produced
- `produced_only`: producing without drilling records
- `all_known`: the union of both lists

Each of these maps to one petroleum-data-engineering question worth
discussing: drilled-but-never-produced wells may be on the abandonment
list; producing-without-drilling records may be a missing-data quality
issue worth chasing.
