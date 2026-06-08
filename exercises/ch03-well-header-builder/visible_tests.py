# Reference happy path
ok = build_well_header(
    name="A", field="X", operator="Y", total_depth=1000,
    well_type="Development", status="Producing",
)
expect_true(isinstance(ok, dict), name="returns a dict")
expect(ok.get("name"), "A", name="name preserved")
expect(ok.get("total_depth"), 1000, name="total_depth preserved")
expect(ok.get("well_type"), "Development", name="well_type preserved")

# Reject zero / negative depth.
# Use kwargs_= to forward the well-header kwargs because the well's `name`
# field collides with expect_raises's own `name=` parameter.
expect_raises(build_well_header, ValueError,
              name="zero total_depth raises ValueError",
              kwargs_=dict(name="A", field="X", operator="Y", total_depth=0,
                           well_type="Development", status="Producing"))
expect_raises(build_well_header, ValueError,
              name="negative total_depth raises ValueError",
              kwargs_=dict(name="A", field="X", operator="Y", total_depth=-100,
                           well_type="Development", status="Producing"))
