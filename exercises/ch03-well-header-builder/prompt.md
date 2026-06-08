A well header is the standard summary record that travels with every
well: name, field, operator, depths, well type, status. Different
operators use slightly different fields, but **the structure is the same
everywhere**; and so is the validation discipline.

Write `build_well_header(**kwargs)` that returns a dictionary
representing a well header. Required keys:

- `name`, `field`, `operator`, `total_depth`, `well_type`, `status`

Validation rules (raise `ValueError` on any violation):

- `total_depth` must be a positive number.
- `well_type` must be one of `"Exploration"`, `"Appraisal"`,
  `"Development"`.
- `status` must be one of `"Drilling"`, `"Completing"`, `"Producing"`,
  `"Shut-in"`, `"Abandoned"`.

On success, return the kwargs as a dict (you may include additional
keys the caller passed). Use `**kwargs` so the function picks up
fields the spec adds later without your code having to change.
