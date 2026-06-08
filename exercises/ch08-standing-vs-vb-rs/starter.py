import numpy as np

# ── Fluid properties for the OML 58 crude (fixed) ─────────────────────────
API = 28.0
gamma_g = 0.80
T_F = 220.0
gamma_gs = 0.80  # no separator correction here, so gamma_gs == gamma_g

PRESSURES = [1000.0, 2000.0, 3000.0, 4000.0]


# ── Correlations (given - do not edit) ────────────────────────────────────
def standing_bubble_point(Rs, gamma_g, T_F, API):
    exponent = 0.00091 * T_F - 0.0125 * API
    return 18.2 * ((Rs / gamma_g) ** 0.83 * 10 ** exponent - 1.4)


def vasquez_beggs_Rs(P, T_F, API, gamma_gs):
    if API <= 30:
        C1, C2, C3 = 0.0362, 1.0937, 25.724
    else:
        C1, C2, C3 = 0.0178, 1.187, 23.931
    return C1 * gamma_gs * P ** C2 * np.exp(C3 * API / (T_F + 460))


# ── Your work ─────────────────────────────────────────────────────────────
def rs_from_standing_pb(P, gamma_g, T_F, API):
    """Closed-form inverse of Standing's Pb correlation, solved for Rs."""
    # TODO: Rs = gamma_g * ((P/18.2 + 1.4) / 10**(0.00091*T_F - 0.0125*API))**(1/0.83)
    pass


def rs_table(pressures):
    """Return {P: {"rs_vb": ..., "rs_standing": ...}} for each pressure."""
    # TODO: for each P, compute rs_vb via vasquez_beggs_Rs and
    #       rs_standing via rs_from_standing_pb, keyed by P
    pass


table = None  # TODO: rs_table(PRESSURES)

print("Rs table:", table)
