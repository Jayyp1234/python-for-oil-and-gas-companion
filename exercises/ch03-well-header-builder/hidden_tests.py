# Reject unknown well_type. Use kwargs_= to side-step the `name` collision.
expect_raises(build_well_header, ValueError,
              name="bad well_type raises ValueError",
              hint="Allowed types: Exploration, Appraisal, Development.",
              kwargs_=dict(name="A", field="X", operator="Y", total_depth=1000,
                           well_type="OilWell", status="Producing"))

# Reject unknown status
expect_raises(build_well_header, ValueError,
              name="bad status raises ValueError",
              hint="Allowed statuses: Drilling, Completing, Producing, Shut-in, Abandoned.",
              kwargs_=dict(name="A", field="X", operator="Y", total_depth=1000,
                           well_type="Development", status="Active"))

# Missing required key - must NOT silently succeed.
try:
    build_well_header(name="A", field="X")
    raised = False
except (ValueError, KeyError, TypeError):
    raised = True
expect_true(raised, name="missing required keys raises an exception",
            hint="Check every required key (name, field, operator, total_depth, well_type, status).")

# Extra keys are preserved (kwargs-friendly).
ok = build_well_header(
    name="A", field="X", operator="Y", total_depth=1000,
    well_type="Development", status="Producing",
    spud_date="2024-08-15", api_number="NG-123",
)
expect(ok.get("spud_date"),  "2024-08-15", name="extra kwargs preserved (spud_date)")
expect(ok.get("api_number"), "NG-123",     name="extra kwargs preserved (api_number)")
