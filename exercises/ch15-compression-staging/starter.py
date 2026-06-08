import numpy as np


# ── Verified gas-compression horsepower (do not edit) ────────────────────
def compression_power(q_mmscfd, P_suction, P_discharge, T_suction_F,
                       Z_avg, gamma_g, k=1.28, eta_adiabatic=0.82):
    """
    Calculate gas compression horsepower.

    Parameters
    ----------
    q_mmscfd : float
        Gas flow rate (MMscf/day).
    P_suction : float
        Suction pressure (psia).
    P_discharge : float
        Discharge pressure (psia).
    T_suction_F : float
        Suction temperature (deg F).
    Z_avg : float
        Average Z-factor across compressor.
    gamma_g : float
        Gas specific gravity.
    k : float
        Ratio of specific heats (Cp/Cv). ~1.28 for natural gas.
    eta_adiabatic : float
        Adiabatic efficiency (typically 0.75-0.85).

    Returns
    -------
    dict
        Compression results.
    """
    T_s = T_suction_F + 459.67  # Rankine
    r = P_discharge / P_suction  # compression ratio

    # Check if staging is needed (r > 4 typically requires multiple stages)
    max_ratio_per_stage = 4.0
    n_stages = int(np.ceil(np.log(r) / np.log(max_ratio_per_stage)))
    r_per_stage = r**(1/n_stages)

    # Adiabatic head per stage
    # HP = (q * Ts * Zs / eta) * (k/(k-1)) * [(r^((k-1)/k)) - 1]
    exponent = (k - 1) / k

    # Total power (HP) using gas horsepower equation
    hp_per_mmscfd = (
        # GPSA adiabatic gas-HP constant: 0.0857 = 3.0303 * (P_base/T_base)
        # = 3.0303 * 14.7/520. Omitting the base-condition ratio inflates HP ~35x.
        (0.0857 / eta_adiabatic) *
        (k / (k - 1)) *
        T_s * Z_avg *
        (r_per_stage**exponent - 1) *
        n_stages
    )

    total_hp = hp_per_mmscfd * q_mmscfd

    # Discharge temperature per stage
    T_discharge_R = T_s * r_per_stage**exponent
    T_discharge_F = T_discharge_R - 459.67

    return {
        "Overall ratio": round(r, 2),
        "Stages": n_stages,
        "Ratio/stage": round(r_per_stage, 2),
        "Total HP": round(total_hp, 0),
        "HP/MMscf/d": round(hp_per_mmscfd, 0),
        "T_discharge (deg F)": round(T_discharge_F, 1),
    }


# ── OML-58 gathering-station compression constants (do not edit) ──────────
R = 20.0            # overall compression ratio (discharge / suction)
Q = 50.0            # gas rate, MMscf/d
T_SUCTION_F = 80.0  # suction temperature, deg F
Z_AVG = 0.95        # average Z-factor across the compressor


def staged_hp(r, n_stages, q_mmscfd, T_suction_F, Z_avg, k=1.28, eta=0.82):
    """Fixed-stage adiabatic compression horsepower (FORCED n_stages).

    Same GPSA formula as compression_power, but n_stages is supplied instead
    of auto-selected, so 1/2/3/4 stages can be compared at a fixed ratio.

    Returns a dict with keys:
      'hp_per_mmscfd' : adiabatic HP per MMscf/d
      'total_hp'      : hp_per_mmscfd * q_mmscfd
      'r_per_stage'   : r ** (1 / n_stages)
      'T_discharge_F' : per-stage discharge temperature (deg F)
    """
    # TODO: r_per_stage = r ** (1 / n_stages)
    # TODO: exponent = (k - 1) / k
    # TODO: T_s = T_suction_F + 459.67            # Rankine
    # TODO: hp_per = ((0.0857 / eta) * (k / (k - 1)) * T_s * Z_avg
    # TODO:           * (r_per_stage ** exponent - 1) * n_stages)
    # TODO: total_hp = hp_per * q_mmscfd
    # TODO: T_discharge_F = T_s * r_per_stage ** exponent - 459.67
    # TODO: return {"hp_per_mmscfd": hp_per, "total_hp": total_hp,
    # TODO:         "r_per_stage": r_per_stage, "T_discharge_F": T_discharge_F}
    pass


# TODO: hp_by_stage = [staged_hp(R, n, Q, T_SUCTION_F, Z_AVG)['hp_per_mmscfd']
# TODO:                for n in [1, 2, 3, 4]]
# TODO: hp1 = hp_by_stage[0]
# TODO: hp4 = hp_by_stage[3]
# TODO: tdisch1 = staged_hp(R, 1, Q, T_SUCTION_F, Z_AVG)['T_discharge_F']
hp_by_stage = None
hp1 = None
hp4 = None
tdisch1 = None

print("HP/MMscf/d by stage count [1,2,3,4]:", hp_by_stage)
print("single-stage discharge temp (deg F):", tdisch1)
