import math
import numpy as np


# ── Fresh inputs the visible tests never used ────────────────────────────
# A different well set, header and transmission pressure. A solution that
# hardcodes the (55, [6,8,6,8], 4773) main answer cannot survive this.
FRESH_WELLS = [{'q': 5.0, 'whp': 500.0, 'L': 1.0},
               {'q': 30.0, 'whp': 380.0, 'L': 10.0}]
FRESH_HEADER = 300.0
FRESH_TRANS = 900.0
gdf = gathering_design(FRESH_WELLS, FRESH_HEADER, FRESH_TRANS, T_F, Z_AVG, GAMMA_G)

expect(gdf['q_total'], 35.0, tol={"abs": 1e-6},
       name="fresh set: q_total = 5 + 30 = 35 MMscf/d")
expect_true(isinstance(gdf['diameters'], list) and len(gdf['diameters']) == 2,
            name="fresh set: two diameters returned")


# ── Independent minimum-diameter recompute (no student call for sizing) ──
# Loop the SAME candidate list ourselves with the embedded weymouth and assert
# the chosen D delivers >= q AND the next-smaller candidate would NOT. This
# proves the student picked the true MINIMUM adequate pipe, not just any pipe.
def _min_diameter(q, whp, L, header):
    for idx, D in enumerate(DIAMETERS):
        if weymouth(whp, header, D, L, GAMMA_G, T_F, Z_AVG) >= q:
            return D, idx
    return DIAMETERS[-1], len(DIAMETERS) - 1


for w, D_student in zip(FRESH_WELLS, gdf['diameters']):
    D_ref, idx_ref = _min_diameter(w['q'], w['whp'], w['L'], FRESH_HEADER)
    expect(D_student, D_ref, name=f"fresh well q={w['q']}: chosen D matches independent minimum")
    # The chosen diameter must meet the rate.
    cap_chosen = weymouth(w['whp'], FRESH_HEADER, D_student, w['L'], GAMMA_G, T_F, Z_AVG)
    expect_true(cap_chosen >= w['q'] - 1e-9,
                name=f"fresh well q={w['q']}: chosen D={D_student} delivers the rate")
    # The next-smaller candidate must be INADEQUATE (i.e. not over-sized).
    if idx_ref > 0:
        D_smaller = DIAMETERS[idx_ref - 1]
        cap_smaller = weymouth(w['whp'], FRESH_HEADER, D_smaller, w['L'], GAMMA_G, T_F, Z_AVG)
        expect_true(cap_smaller < w['q'],
                    name=f"fresh well q={w['q']}: next-smaller D={D_smaller} is inadequate (minimum, not over-sized)")


# ── Independent power recompute (no student call) ───────────────────────
# Call compression_power directly on the fresh q_total and match total_hp.
_ref_station = compression_power(35.0, FRESH_HEADER, FRESH_TRANS, T_F, Z_AVG, GAMMA_G)
expect(gdf['total_hp'], _ref_station['Total HP'], tol={"rel": 1e-3},
       name="fresh set: total_hp matches an independent compression_power call")


# ── Physical relationship 1: every chosen line meets capacity (main set) ─
gd_main = gathering_design(WELLS, HEADER_PSIA, TRANSMISSION_PSIA, T_F, Z_AVG, GAMMA_G)
for w, D in zip(WELLS, gd_main['diameters']):
    cap = weymouth(w['whp'], HEADER_PSIA, D, w['L'], GAMMA_G, T_F, Z_AVG)
    expect_true(cap >= w['q'] - 1e-9,
                name=f"main well q={w['q']}: capacity met by chosen D={D}")


# ── Physical relationship 2: longer line at same rate -> larger pipe ─────
# Two wells identical except length. The longer one must take a >= diameter,
# and a clearly long line must take a STRICTLY larger pipe than a short one.
LEN_WELLS = [{'q': 12.0, 'whp': 400.0, 'L': 2.0},
             {'q': 12.0, 'whp': 400.0, 'L': 20.0}]
gd_len = gathering_design(LEN_WELLS, 250.0, 1000.0, T_F, Z_AVG, GAMMA_G)
expect_true(gd_len['diameters'][1] >= gd_len['diameters'][0],
            name="same rate, longer line needs a diameter >= the shorter line")
expect_true(gd_len['diameters'][1] > gd_len['diameters'][0],
            name="2-mile vs 20-mile at 12 MMscf/d: the long line takes a strictly larger pipe",
            hint="Longer pipe -> more friction -> bigger diameter for the same rate.")


# ── Physical relationship 3: station HP scales linearly with q_total ─────
# The station only sees commingled throughput, so doubling q_total doubles HP.
_hp_q = compression_power(35.0, FRESH_HEADER, FRESH_TRANS, T_F, Z_AVG, GAMMA_G)['Total HP']
_hp_2q = compression_power(70.0, FRESH_HEADER, FRESH_TRANS, T_F, Z_AVG, GAMMA_G)['Total HP']
expect(_hp_2q / _hp_q, 2.0, tol={"rel": 1e-3},
       name="station HP is linear in q_total (double throughput -> double HP)")


# ── Physical relationship 4: ratio and stages match the station dict ─────
_r = TRANSMISSION_PSIA / HEADER_PSIA
_stages = int(math.ceil(math.log(_r) / math.log(4.0)))
expect(gd_main['station']['Overall ratio'], round(_r, 2), tol={"abs": 1e-6},
       name="overall compression ratio = transmission / header")
expect(gd_main['station']['Stages'], _stages,
       name="number of stages = ceil(ln r / ln 4)")
