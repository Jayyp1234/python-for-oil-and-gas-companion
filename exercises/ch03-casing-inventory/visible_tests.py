expect_true(isinstance(casing_program, list), name="casing_program is a list")
expect(len(casing_program), 5, name="five casings")

names = [row[0] for row in casing_program]
expect_true(set(names) == {"Conductor", "Surface", "Intermediate", "Production", "Liner"},
            name="all five casing names present",
            hint="Use the names from the table - Conductor, Surface, Intermediate, Production, Liner.")

# casing_at_depth at the published reference depths
expect(casing_at_depth(4000),  "Intermediate", name="casing_at_depth(4000)  → Intermediate")
expect(casing_at_depth(9500),  "Production",   name="casing_at_depth(9500)  → Production")
expect(casing_at_depth(12000), "Liner",        name="casing_at_depth(12000) → Liner")
expect(casing_at_depth(300),   "Conductor",    name="casing_at_depth(300)   → Conductor")
