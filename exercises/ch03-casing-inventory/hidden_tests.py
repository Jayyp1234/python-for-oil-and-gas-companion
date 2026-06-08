# Each row must be a tuple - that's the data-modelling point of this exercise.
for i, row in enumerate(casing_program):
    expect_true(isinstance(row, tuple),
                name=f"casing_program[{i}] is a tuple",
                hint="Use parentheses: ('Conductor', 36, 192, 'X-52', 500). Lists would also store the data, but the chapter teaches tuples for permanent specs.")
    expect(len(row), 5, name=f"casing_program[{i}] has 5 fields")

# Boundary case: at exactly 6500 ft, Intermediate (which sits at 6500) is the answer.
expect(casing_at_depth(6500), "Intermediate",
       name="exactly at the setting depth, that casing is returned")

# Below the conductor → Conductor (the shallowest still ≥ depth).
expect(casing_at_depth(0), "Conductor",
       name="surface depth → Conductor")

# Beyond all casings → None (no casing protects you down there).
expect(casing_at_depth(15000), None,
       name="below the deepest casing → None")
