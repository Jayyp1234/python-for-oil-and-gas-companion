import numpy as np
import math

DIAMETERS_REF = [24, 30, 36, 42, 48]


# ── Independent diameter picker (does NOT call field_development) ─────────
# Uses the embedded, verified weymouth directly to find the smallest line
# size whose capacity meets the plateau.
def _pick_diameter(P_in, P_out, L_km, gamma_g, T_F, Z_avg, plateau):
    L_miles = L_km * 0.621371
    for D in DIAMETERS_REF:
        if weymouth(P_in, P_out, D, L_miles, gamma_g, T_F, Z_avg) >= plateau:
            return D
    return None


# ── Fresh field: every input differs from the visible OML-58 case ────────
# reserves=300 Bscf, plateau=150, per_well=30, RF=0.75, L=120 km,
# P_in=1100, P_out=700, P_suction=500, T=90 F, Z=0.90, gamma=0.70.
# A plan that hardcodes the OML-58 answers (8 wells, 5.48 yr, 24 in, 7767 hp)
# cannot survive this.
_fresh = field_development(300.0, 150.0, 30.0, 0.75, 120.0,
                           1100.0, 700.0, 500.0, 90.0, 0.90, 0.70)

# Independent recompute of every scalar, with NO call to field_development.
_n_ref = math.ceil(150.0 / 30.0)                       # = 5
_years_ref = 0.75 * 300.0 * 1000.0 / 150.0 / 365.0     # plateau life
_D_ref = _pick_diameter(1100.0, 700.0, 120.0, 0.70, 90.0, 0.90, 150.0)
_station_ref = compression_power(150.0, 500.0, 1100.0, 90.0, 0.90, 0.70)
_hp_ref = _station_ref["Total HP"]

expect(_fresh["n_wells"], _n_ref,
       name="fresh field: n_wells = ceil(150/30) = 5 (independent recompute)",
       hint="Different field -> different well count; do not hardcode 8.")
expect(_fresh["plateau_years"], _years_ref, tol={"rel": 1e-3},
       name="fresh field: plateau_years matches independent volume recompute")
expect(_fresh["D_transmission"], _D_ref,
       name="fresh field: D_transmission matches an independent Weymouth search")
expect(_fresh["total_hp"], _hp_ref, tol={"rel": 1e-3},
       name="fresh field: total_hp matches a direct compression_power call")

# ── Conservation identity at the fresh field (defeats any fabricated life) ─
expect(_fresh["plateau_years"] * 365.0 * 150.0, 0.75 * 300.0 * 1000.0,
       tol={"rel": 1e-3},
       name="fresh field: plateau_years*365*plateau == recoverable gas",
       hint="Volume conservation must hold for ANY field, not just the base case.")

# ── Enough wells to actually hold the plateau ────────────────────────────
expect_true(_fresh["n_wells"] * 30.0 >= 150.0,
            name="fresh field: n_wells * per_well >= plateau (capacity adequate)",
            hint="Rounding UP guarantees the well count can sustain the plateau.")

# ── True minimum sizing: the chosen line delivers, the next-smaller fails ─
# Use a duty whose answer is NOT the smallest candidate so a strictly-smaller
# diameter exists to test against. At P_in=1200, P_out=800, 200 km, a 400
# MMscf/d plateau needs 30 in: a 24-in line carries only ~301 MMscf/d.
_big = field_development(500.0, 400.0, 25.0, 0.80, 200.0,
                         1200.0, 800.0, 600.0, 80.0, 0.92, 0.65)
_L_miles_big = 200.0 * 0.621371
_D_big = _big["D_transmission"]
expect_true(_D_big in DIAMETERS_REF,
            name="big-plateau field: D_transmission is a standard size")
# (a) the chosen diameter delivers the plateau
expect_true(
    weymouth(1200.0, 800.0, _D_big, _L_miles_big, 0.65, 80.0, 0.92) >= 400.0,
    name="big-plateau field: chosen diameter actually delivers the plateau",
    hint="weymouth(P_in,P_out,D,L_miles,...) must be >= plateau.")
# (b) the next-smaller standard size does NOT deliver -> true minimum
_idx = DIAMETERS_REF.index(_D_big)
expect_true(_idx >= 1,
            name="big-plateau field: chosen size is not the smallest candidate (minimum is testable)")
_D_smaller = DIAMETERS_REF[_idx - 1]
expect_true(
    weymouth(1200.0, 800.0, _D_smaller, _L_miles_big, 0.65, 80.0, 0.92) < 400.0,
    name="big-plateau field: the next-smaller line is inadequate (true minimum sizing)",
    hint="If a smaller line also worked, you did not pick the minimum diameter.")

# ── Monotone sizing: doubling the plateau cannot shrink the line ─────────
# Base 200 MMscf/d vs a 2x (400 MMscf/d) field, same pipeline conditions.
_base = field_development(500.0, 200.0, 25.0, 0.80, 200.0,
                          1200.0, 800.0, 600.0, 80.0, 0.92, 0.65)
expect_true(_big["D_transmission"] >= _base["D_transmission"],
            name="doubling the plateau does not reduce the required diameter",
            hint="Weymouth capacity rises with D, so more rate needs >= the same pipe.")
expect_true(_big["D_transmission"] > _base["D_transmission"],
            name="2x plateau (400 vs 200 MMscf/d) forces a strictly larger line here")

# ── Compression scales linearly with rate at fixed pressures ─────────────
# total_hp is proportional to q for the same suction/discharge, so the 400-rate
# station must be exactly 2x the 200-rate station -- an independent relationship.
expect(_big["total_hp"] / _base["total_hp"], 2.0, tol={"rel": 1e-3},
       name="compression hp scales linearly with throughput (400/200 = 2x)",
       hint="At fixed P_suction/P_discharge, HP is proportional to q_mmscfd.")

# ── Reported total_hp is genuinely the station's Total HP ─────────────────
expect(_base["total_hp"], _base["station"]["Total HP"], tol={"abs": 1e-9},
       name="total_hp equals station['Total HP'] (no separate fabricated number)")

# ── Compression boosts pressure: discharge ratio > 1 and stages >= 1 ─────
expect_true(_fresh["station"]["Overall ratio"] > 1.0,
            name="fresh field: compression ratio P_in/P_suction > 1 (a real boost)")
expect_true(_fresh["station"]["Stages"] >= 1,
            name="fresh field: at least one compression stage")
