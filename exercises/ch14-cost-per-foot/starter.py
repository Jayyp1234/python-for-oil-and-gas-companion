import numpy as np


# ── OML-58 bit-economics constants (do not edit) ─────────────────────────
BIT_COST = 25000.0              # cost of one PDC bit, USD
TRIP_HOURS = 18.0              # round-trip time to change the bit, hr
SPREAD_RATE_PER_HR = 280000 / 24  # rig spread rate, USD/hr ($280k/day)
ROP0 = 80.0                    # initial rate of penetration, ft/hr
DECLINE = 0.00035             # ROP exponential decline, 1/ft


def cost_per_foot(F, bit_cost, trip_hours, spread_rate, rop0, decline):
    """Cost per foot of drilling F ft on one bit run before tripping.

    ROP declines exponentially with footage f: ROP(f) = rop0 * exp(-decline*f).
    Drilling time is the closed-form integral of 1/ROP from 0 to F:
        drill_hours = (exp(decline*F) - 1) / (rop0 * decline)
    Total charged time = trip_hours + drill_hours, and
        CPF = (bit_cost + spread_rate * total_hours) / F      [USD/ft]
    """
    # TODO: drill_hours = (np.exp(decline * F) - 1.0) / (rop0 * decline)
    # TODO: total_hours = trip_hours + drill_hours
    # TODO: return float((bit_cost + spread_rate * total_hours) / F)
    pass


def optimal_footage(bit_cost, trip_hours, spread_rate, rop0, decline,
                    f_grid=np.arange(500, 8000, 10.0)):
    """Footage that minimizes cost per foot, scanned over f_grid.

    Returns (F_opt, cpf_min): the grid footage with the lowest CPF and that
    minimum cost per foot (USD/ft).
    """
    # TODO: cpfs = np.array([
    # TODO:     cost_per_foot(F, bit_cost, trip_hours, spread_rate, rop0, decline)
    # TODO:     for F in f_grid
    # TODO: ])
    # TODO: i = int(np.argmin(cpfs))
    # TODO: return float(f_grid[i]), float(cpfs[i])
    pass


# TODO: cpf_at_2300 = cost_per_foot(2300.0, BIT_COST, TRIP_HOURS,
# TODO:                             SPREAD_RATE_PER_HR, ROP0, DECLINE)
# TODO: f_opt, cpf_min = optimal_footage(BIT_COST, TRIP_HOURS,
# TODO:                                  SPREAD_RATE_PER_HR, ROP0, DECLINE)
cpf_at_2300 = None
f_opt = None
cpf_min = None

print("CPF at 2300 ft (USD/ft):", cpf_at_2300)
print("optimal footage (ft):", f_opt, "  min CPF (USD/ft):", cpf_min)
