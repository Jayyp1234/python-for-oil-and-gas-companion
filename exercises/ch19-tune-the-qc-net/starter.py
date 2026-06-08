import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


# ── Verified Chapter 19 well generator + fault injector (do not edit) ─────
ARCHIE = dict(a=0.81, m=2.0, n=2.0, Rw=0.04)


def make_well(wid, seed, top=9000.0, n=420):
    """One depth-ordered well whose logs are consistent with facies, porosity
    and Archie water saturation -- the single rock model the pipeline inverts."""
    rng = np.random.default_rng(seed)
    depth = top + 0.5 * np.arange(n)
    edges = np.sort(rng.integers(8, n - 8, rng.integers(8, 13) - 1))
    facies = np.zeros(n, int)
    for seg, f in zip(np.split(np.arange(n), edges),
                      rng.choice([0, 1, 2, 3], len(edges) + 1, p=[0.38, 0.22, 0.20, 0.20])):
        facies[seg] = f
    Vsh = np.clip(np.where(facies == 0, 0.82, np.where(facies == 3, 0.55, 0.15)) + rng.normal(0, 0.06, n), 0, 1)
    base = np.where(facies == 0, 0.06, np.where(facies == 3, 0.14, 0.24))
    bed_q = np.zeros(n)
    for seg in np.split(np.arange(n), edges):
        bed_q[seg] = rng.uniform(-0.10, 0.05)
    phi = np.clip((base + bed_q) * (1 - 0.4 * Vsh) + rng.normal(0, 0.018, n), 0.02, 0.34)
    Sw = np.where(facies == 2, rng.uniform(0.25, 0.68, n), np.where(facies == 1, 0.88, 0.95))
    Sw = np.clip(Sw + rng.normal(0, 0.05, n), 0.12, 1.0)
    gas = (facies == 2) & (Sw < 0.45)
    GR = 18 * (1 - Vsh) + 135 * Vsh + rng.normal(0, 7, n)
    RHOB = (2.65 + 0.03 * Vsh) * (1 - phi) + np.where(gas, 0.6, 1.0) * phi + rng.normal(0, 0.035, n)
    NPHI = phi + 0.30 * Vsh - np.where(gas, 0.08, 0.0) + rng.normal(0, 0.025, n)
    a, m, nn, Rw = ARCHIE.values()
    RT = np.clip(a * Rw / (np.clip(phi, 0.03, 1) ** m * Sw ** nn) * np.exp(rng.normal(0, 0.22, n)), 0.2, 2000)
    return pd.DataFrame({"WELL": wid, "DEPTH": depth, "GR": GR, "RHOB": RHOB, "NPHI": NPHI,
                         "RT": RT, "facies": facies, "PHI_true": phi, "SW_true": Sw})


# Four KNOWN magnitude faults at fixed rows (so "caught all four" is achievable).
FAULTS = {"washout": list(range(50, 58)), "rt_spike_a": [120], "rt_spike_b": [240], "nphi_spike": [300]}


def broken_well(seed=42):
    """make_well, then inject the four known faults. Returns the broken DataFrame."""
    new = make_well("OD-007", seed=seed)
    new.loc[FAULTS["washout"], "RHOB"] = 1.60 + np.random.default_rng(1).normal(0, 0.04, len(FAULTS["washout"]))
    new.loc[FAULTS["rt_spike_a"], "RT"] = 4200.0
    new.loc[FAULTS["rt_spike_b"], "RT"] = 5000.0
    new.loc[FAULTS["nphi_spike"], "NPHI"] = 0.62
    return new
# ── end do-not-edit ──────────────────────────────────────────────────────


def qc_sweep(contaminations=(0.02, 0.04, 0.06, 0.10, 0.15), seed=42):
    """Sweep isolation-forest contamination; for each value report faults caught
    and good samples wrongly quarantined.

    Returns (sweep, lowest_c):
      sweep    = {round(c,3): {'faults_caught': int, 'false_alarms': int, 'n_flag': int}}
      lowest_c = smallest contamination whose faults_caught == 4 (float), else None
    """
    # TODO: new = broken_well(seed=seed)
    # TODO: Xq = StandardScaler().fit_transform(
    # TODO:     np.column_stack([new.GR, new.RHOB, new.NPHI, np.log10(new.RT)]))
    # TODO: bad_rows = set(sum(FAULTS.values(), []))
    # TODO: sweep = {}
    # TODO: for c in contaminations:
    # TODO:     flag = IsolationForest(contamination=c, random_state=0).fit(Xq).predict(Xq) == -1
    # TODO:     faults_caught = sum(any(flag[r] for r in rows) for rows in FAULTS.values())
    # TODO:     false_alarms = int(sum(flag[i] and i not in bad_rows for i in range(len(new))))
    # TODO:     sweep[round(float(c), 3)] = dict(faults_caught=int(faults_caught),
    # TODO:                                       false_alarms=false_alarms, n_flag=int(flag.sum()))
    # TODO: hits = [c for c, v in sweep.items() if v['faults_caught'] == 4]
    # TODO: lowest_c = float(min(hits)) if hits else None
    # TODO: return sweep, lowest_c
    return {}, None


# TODO: sweep, lowest_c = qc_sweep()
sweep = None
lowest_c = None

print("QC sweep:", sweep)
print("lowest contamination catching all four faults:", lowest_c)
