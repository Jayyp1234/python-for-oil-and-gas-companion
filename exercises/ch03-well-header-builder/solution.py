REQUIRED   = ("name", "field", "operator", "total_depth", "well_type", "status")
TYPES_OK   = {"Exploration", "Appraisal", "Development"}
STATUS_OK  = {"Drilling", "Completing", "Producing", "Shut-in", "Abandoned"}


def build_well_header(**kwargs):
    for key in REQUIRED:
        if key not in kwargs:
            raise ValueError(f"missing required field {key!r}")

    if not isinstance(kwargs["total_depth"], (int, float)) or kwargs["total_depth"] <= 0:
        raise ValueError(f"total_depth must be a positive number, got {kwargs['total_depth']!r}")

    if kwargs["well_type"] not in TYPES_OK:
        raise ValueError(f"well_type must be one of {sorted(TYPES_OK)}, got {kwargs['well_type']!r}")

    if kwargs["status"] not in STATUS_OK:
        raise ValueError(f"status must be one of {sorted(STATUS_OK)}, got {kwargs['status']!r}")

    return dict(kwargs)


h = build_well_header(
    name="OD-003",
    field="OML 58",
    operator="National Petroleum Development Co.",
    total_depth=12400,
    well_type="Development",
    status="Producing",
)
print(h)
