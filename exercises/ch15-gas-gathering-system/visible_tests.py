import numpy as np

# gathering_design exists and the output variables are wired up.
expect_true(callable(gathering_design), name="gathering_design is a function")
expect_true(isinstance(gd, dict) and {'diameters', 'q_total', 'station', 'total_hp'} <= set(gd),
            name="gd is a dict with the required keys",
            hint="Return keys 'diameters', 'q_total', 'station', 'total_hp'.")

# ── Total gathered rate: simple sum of the four well rates ───────────────
# 10 + 15 + 8 + 22 = 55 MMscf/d.
expect(q_total, 55.0, tol={"abs": 1e-6},
       name="q_total = sum of well rates = 55 MMscf/d",
       hint="Add up every well's 'q'.")

# ── Station horsepower to boost 55 MMscf/d from 250 -> 1000 psia ─────────
expect(total_hp, 4773.0, tol={"abs": 50.0},
       name="station total HP ~ 4773 hp for 55 MMscf/d boosted 250 -> 1000 psia",
       hint="Call compression_power(q_total, header, transmission, T_F, Z_avg, gamma_g).")

# ── Diameters: a length-4 list of commercial sizes ──────────────────────
expect_true(isinstance(diameters, list) and len(diameters) == 4,
            name="diameters is a length-4 list (one per well)")
expect_true(all(4 <= D <= 16 for D in diameters),
            name="every chosen diameter is a commercial size (4..16 in)",
            hint="Pick from DIAMETERS = [4, 6, 8, 10, 12, 16].")

# ── Duty ordering: the toughest well never gets a smaller line ───────────
# Well 3 (index 3): 22 MMscf/d over 8 miles is the hardest duty.
# Well 2 (index 2): 8 MMscf/d over 3 miles is the easiest.
expect_true(diameters[3] >= diameters[2],
            name="the 22 MMscf/d / 8-mile well needs >= the 8 MMscf/d / 3-mile well",
            hint="Higher rate over a longer line cannot need a smaller pipe.")

# ── Every chosen line actually delivers its well's rate ─────────────────
for w, D in zip(WELLS, diameters):
    cap = weymouth(w['whp'], HEADER_PSIA, D, w['L'], GAMMA_G, T_F, Z_AVG)
    expect_true(cap >= w['q'] - 1e-9,
                name=f"chosen D={D} delivers >= {w['q']} MMscf/d for whp={w['whp']}, L={w['L']}",
                hint="The selected diameter must meet the well rate via Weymouth.")
