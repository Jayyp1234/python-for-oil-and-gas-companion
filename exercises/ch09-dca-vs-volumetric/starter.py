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
    # TODO: return 7758 * area_acres * h_ft * phi * (1 - sw) / bo
    pass


def volumetric_eur(ooip, rf):
    """Recoverable volume (STB) at recovery factor rf: ooip * rf."""
    # TODO: return ooip * rf
    pass


def reconcile(area_acres, h_ft, phi, sw, bo, rf, dca_eur_bbl):
    """Compare volumetric EUR to a DCA EUR; return {ooip, eur_vol, eur_dca, ratio}."""
    # TODO: ooip = volumetric_ooip(area_acres, h_ft, phi, sw, bo)
    # TODO: eur_vol = volumetric_eur(ooip, rf)
    # TODO: ratio = dca_eur_bbl / eur_vol
    # TODO: return {"ooip": ooip, "eur_vol": eur_vol, "eur_dca": float(dca_eur_bbl), "ratio": ratio}
    pass


report = None  # TODO: reconcile(AREA_ACRES, H_FT, PHI, SW, BO, RF, DCA_EUR_BBL)

if report is None:
    print("report: None")
else:
    print(f"OOIP     = {report['ooip']:,.0f} STB")
    print(f"EUR_vol  = {report['eur_vol']:,.0f} STB")
    print(f"EUR_dca  = {report['eur_dca']:,.0f} bbl")
    print(f"ratio    = {report['ratio']:.4f}  (DCA / volumetric)")
