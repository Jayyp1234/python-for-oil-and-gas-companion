# ── Verified McKetta-Wehe / Bukacek field-unit correlation (do not edit) ──
def water_content(T_F, P_psia):
    """Saturated water content of a sweet gas, lb water / MMscf.

    Bukacek-form fit of the McKetta-Wehe chart in field units:
        W = A / P + B
    with T_R = T_F + 459.67 (deg Rankine),
        A = 10**(-2984.404 / T_R + 10.05791),
        B = 10**(-2111.516 / T_R +  4.40081).
    The constants were regressed to reproduce McKetta-Wehe sweet-gas chart
    reads to within chart-reading accuracy. The sweet-gas chart is essentially
    gravity-insensitive, so gas gravity does not enter the correlation.
    """
    T_R = T_F + 459.67
    A = 10 ** (-2984.404 / T_R + 10.05791)
    B = 10 ** (-2111.516 / T_R + 4.40081)
    return A / P_psia + B


# ── OML-58 dehydration constants (do not edit) ───────────────────────────
GAMMA_G = 0.65        # gas gravity (documented; sweet-gas chart is gravity-insensitive)
P_PSIA = 1000.0       # operating / pipeline pressure, psia
T_INLET_F = 100.0     # contactor inlet temperature, deg F
T_DEWPOINT_F = -10.0  # contractual pipeline dew-point spec, deg F


def dehydration(T_inlet_F, P_psia, T_dewpoint_F):
    """Dehydration duty for a sweet gas dried to a dew-point spec.

    Returns a dict (all lb water / MMscf):
      'W_in'      = water_content(T_inlet_F, P_psia)     -- inlet saturation
      'W_out'     = water_content(T_dewpoint_F, P_psia)  -- water left at the spec
      'W_removed' = W_in - W_out                         -- contactor duty
    Both W_in and W_out are evaluated at the SAME pressure P_psia.
    """
    # TODO: W_in = water_content(T_inlet_F, P_psia)
    # TODO: W_out = water_content(T_dewpoint_F, P_psia)
    # TODO: W_removed = W_in - W_out
    # TODO: return {"W_in": W_in, "W_out": W_out, "W_removed": W_removed}
    pass


# TODO: dh = dehydration(T_INLET_F, P_PSIA, T_DEWPOINT_F)
dh = None
w_in = None if dh is None else dh["W_in"]
w_out = None if dh is None else dh["W_out"]
w_removed = None if dh is None else dh["W_removed"]

print("W_in  (lb/MMscf):", w_in)
print("W_out (lb/MMscf):", w_out)
print("W_removed (lb/MMscf):", w_removed)
