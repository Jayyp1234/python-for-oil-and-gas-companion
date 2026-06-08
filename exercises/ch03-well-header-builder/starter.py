def build_well_header(**kwargs):
    """
    Validate kwargs against the schema, then return them as a dict.

    Raises ValueError if any required key is missing, total_depth is not
    positive, or well_type / status is outside the allowed values.
    """
    # TODO
    pass


h = build_well_header(
    name="OD-003",
    field="OML 58",
    operator="National Petroleum Development Co.",
    total_depth=12400,
    well_type="Development",
    status="Producing",
)
print(h)
