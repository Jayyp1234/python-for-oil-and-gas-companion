import numpy as np

# Functions exist.
expect_true(callable(cost_per_foot), name="cost_per_foot is a function")
expect_true(callable(optimal_footage), name="optimal_footage is a function")

# ── CPF magnitude anchor at a fixed footage ─────────────────────────────
# At 2300 ft on the default OML-58 bit the cost per foot is ~$326/ft.
expect(cpf_at_2300, 326.21, tol={"abs": 1.0},
       name="CPF at 2300 ft ~ $326/ft",
       hint="CPF = (bit_cost + spread_rate*(trip_hours + drill_hours)) / F.")

# ── The grid optimum lands near 2300 ft (grid step is 10 ft) ────────────
expect(f_opt, 2300.0, tol={"abs": 20.0},
       name="optimal footage ~ 2300 ft",
       hint="Minimize cost_per_foot over f_grid and return the argmin footage.")
expect(cpf_min, 326.21, tol={"abs": 1.0},
       name="minimum CPF ~ $326/ft",
       hint="That's the lowest CPF on the grid; it equals CPF at the optimum.")

# ── U-shaped curve: an interior minimum, costly at both ends ─────────────
# Trip too early: the fixed trip + bit cost is spread over too little footage.
expect_true(cost_per_foot(500.0, BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR,
                          ROP0, DECLINE) > cpf_min,
            name="tripping too early (500 ft) costs more than the optimum",
            hint="Short runs amortize the trip cost poorly.")
# Trip too late: drilling on with a worn, slow bit burns spread rate per foot.
expect_true(cost_per_foot(7000.0, BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR,
                          ROP0, DECLINE) > cpf_min,
            name="drilling too long (7000 ft) costs more than the optimum",
            hint="A worn bit drills slowly; the spread rate per foot climbs.")

# CPF magnitudes at the two endpoints (real numbers from the solution).
expect(cost_per_foot(500.0, BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR,
                     ROP0, DECLINE), 629.4, tol={"abs": 5.0},
       name="CPF at 500 ft ~ $629/ft (trip-dominated)")
expect(cost_per_foot(7000.0, BIT_COST, TRIP_HOURS, SPREAD_RATE_PER_HR,
                     ROP0, DECLINE), 663.8, tol={"abs": 5.0},
       name="CPF at 7000 ft ~ $664/ft (worn-bit-dominated)")
