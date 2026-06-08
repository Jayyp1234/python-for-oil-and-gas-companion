import numpy as np


# ── Verified Weymouth pipeline-capacity equation (do not edit) ───────────
def weymouth(P1, P2, D_in, L_miles, gamma_g, T_avg_F, Z_avg, E=0.92):
    """Weymouth equation for gas pipeline capacity (MMscf/day)."""
    Tb = 520
    Pb = 14.73
    T_R = T_avg_F + 459.67

    q = 433.5 * (Tb/Pb) * E * (
        (P1**2 - P2**2) * D_in**(16/3) /
        (gamma_g * T_R * Z_avg * L_miles)
    )**0.5

    return q / 1e6


# ── Book constants for Exercise 15.6 (do not edit) ───────────────────────
D_EXISTING = 20.0    # existing pipeline inner diameter, in
Q_EXISTING = 120.0   # existing deliverable capacity, MMscf/d
Q_DEMAND = 180.0     # new required demand, MMscf/d


def loop_design(D_existing, q_existing, q_demand):
    """Size a parallel (looped) line to meet a higher gas demand.

    Parallel pipes between the same two pressures ADD their capacities, and
    Weymouth capacity scales as q ~ D**(8/3) at fixed P1, P2, L. Returns a dict:
      'q_loop'   = q_demand - q_existing (MMscf/d the loop must add)
      'D_loop'   = D_existing * (q_loop  / q_existing)**(3/8)  (in)
      'D_single' = D_existing * (q_demand / q_existing)**(3/8) (in)
    """
    # TODO: q_loop = q_demand - q_existing
    # TODO: D_loop = D_existing * (q_loop / q_existing) ** (3/8)
    # TODO: D_single = D_existing * (q_demand / q_existing) ** (3/8)
    # TODO: return {'q_loop': q_loop, 'D_loop': D_loop, 'D_single': D_single}
    pass


# TODO: ld = loop_design(D_EXISTING, Q_EXISTING, Q_DEMAND)
# TODO: d_loop = ld['D_loop']
# TODO: d_single = ld['D_single']
# TODO: q_loop = ld['q_loop']
ld = None
d_loop = None
d_single = None
q_loop = None

print("loop capacity needed (MMscf/d):", q_loop)
print("loop diameter (in):", d_loop)
print("single-replacement diameter (in):", d_single)
