import numpy as np


# ── OD-009 volumetric inputs (OML 58) + chapter DCA result ───────────────
AREA_ACRES = 160.0
H_FT = 30.0
PHI = 0.18
SW = 0.25
BO = 1.2
RF = 0.15
DCA_EUR_BBL = 540000.0


def volumetric_ooip(area_acres, h_ft, phi, sw, bo):
    """Original oil in place (STB): 7758 * A * h * phi * (1 - Sw) / Bo."""
    return 7758.0 * area_acres * h_ft * phi * (1.0 - sw) / bo


def volumetric_eur(ooip, rf):
    """Recoverable volume (STB) at recovery factor rf: ooip * rf."""
    return ooip * rf


def reconcile(area_acres, h_ft, phi, sw, bo, rf, dca_eur_bbl):
    """Compare volumetric EUR to a DCA EUR; return {ooip, eur_vol, eur_dca, ratio}."""
    ooip = volumetric_ooip(area_acres, h_ft, phi, sw, bo)
    eur_vol = volumetric_eur(ooip, rf)
    ratio = dca_eur_bbl / eur_vol
    return {
        "ooip": float(ooip),
        "eur_vol": float(eur_vol),
        "eur_dca": float(dca_eur_bbl),
        "ratio": float(ratio),
    }


report = reconcile(AREA_ACRES, H_FT, PHI, SW, BO, RF, DCA_EUR_BBL)

print(f"OOIP     = {report['ooip']:,.0f} STB")
print(f"EUR_vol  = {report['eur_vol']:,.0f} STB")
print(f"EUR_dca  = {report['eur_dca']:,.0f} bbl")
print(f"ratio    = {report['ratio']:.4f}  (DCA / volumetric)")
