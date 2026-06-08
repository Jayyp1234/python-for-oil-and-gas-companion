import numpy as np

# ── Independent recompute of F at the 2400-psi step (defeat hardcoding) ───
# Rebuild the underground withdrawal from the raw scalars, not F_full.
_Np = 1_500_000.0
_Bo = 1.290
_Rs = 480.0
_Bg = 0.00150
_Rp = 720.0            # Gp/Np at this step
_F_2400 = _Np * (_Bo + (_Rp - _Rs) * _Bg) + 0.0 * Bw
expect(F_full[2], _F_2400, tol={"rel": 1e-9},
       name="F_full at 2400 psi matches an independent scalar recompute")
# Sanity: that equals 2,475,000 RB.
expect(F_full[2], 2_475_000.0, tol={"rel": 1e-9},
       name="F_full at 2400 psi = 2,475,000 RB")

# The naive shortcut at the same step is strictly smaller by the gas term.
_F_naive_2400 = _Np * _Bo
expect(F_naive[2], _F_naive_2400, tol={"rel": 1e-9},
       name="F_naive at 2400 psi = Np*Bo")
expect(F_full[2] - F_naive[2], _Np * (_Rp - _Rs) * _Bg, tol={"rel": 1e-9},
       name="gap at 2400 psi = Np*(Rp-Rs)*Bg (the produced free gas)")

# ── Recompute the whole F/Eo vectors independently from the dataset ───────
_Rp_vec = Gp_scf / Np_stb
_F_ref = Np_stb * (Bo + (_Rp_vec - Rs) * Bg) + Wp_stb * Bw
_Eo_ref = (Bo - Boi) + (Rsi - Rs) * Bg
for i in range(3):
    expect(F_full[i], _F_ref[i], tol={"rel": 1e-9},
           name=f"F_full[{i}] matches the full-MBE recompute")
    expect(Eo[i], _Eo_ref[i], tol={"rel": 1e-9},
           name=f"Eo[{i}] includes the (Rsi-Rs)*Bg liberated-gas term")

# ── below_pb_terms on a FRESH below-Pb step (different numbers) ───────────
# Independent step: deeper drawdown, more gas evolved.
_Pf  = np.array([2200.0])
_Npf = np.array([1_800_000.0])
_Bof = np.array([1.265])
_Rsf = np.array([430.0])
_Bgf = np.array([0.00180])
_Rpf = np.array([810.0])
_Gpf = _Rpf * _Npf
_Wpf = np.zeros(1)
_Ff, _Eof = below_pb_terms(_Pf, _Npf, _Gpf, _Wpf, _Bof, _Bgf, _Rsf, Bw)

_F_fresh = _Npf[0] * (_Bof[0] + (_Rpf[0] - _Rsf[0]) * _Bgf[0]) + 0.0
_Eo_fresh = (_Bof[0] - Boi) + (Rsi - _Rsf[0]) * _Bgf[0]
expect(_Ff[0], _F_fresh, tol={"rel": 1e-9},
       name="fresh-step F matches the full underground-withdrawal formula")
expect(_Eof[0], _Eo_fresh, tol={"rel": 1e-9},
       name="fresh-step Eo matches (Bo-Boi)+(Rsi-Rs)*Bg")

# The fresh step's gas term is non-zero and positive (Rp > Rs below Pb).
expect_true(_Ff[0] > _Npf[0] * _Bof[0],
            name="fresh-step full F exceeds the naive Np*Bo",
            hint="Below Pb, Rp > Rs, so (Rp - Rs)*Bg adds to F.")

# ── naive_F is a pure Np*Bo multiply on any inputs ────────────────────────
expect(naive_F(np.array([2.0e6]), np.array([1.4]))[0], 2.0e6 * 1.4,
       tol={"rel": 1e-9},
       name="naive_F(Np, Bo) = Np*Bo")

# ── Physical anchors ──────────────────────────────────────────────────────
# 1) At the bubble point the gas term must vanish (Rp = Rs there).
expect(F_gap[0], 0.0, tol={"abs": 1e-6},
       name="no gas-term gap at the bubble point",
       hint="At Pb, Rp = Rs = 600, so (Rp - Rs)*Bg = 0.")

# 2) The naive method always UNDERstates withdrawal below Pb -> all gaps >= 0,
#    and they grow monotonically as more free gas is produced.
expect_true(bool((F_gap >= -1e-6).all()),
            name="ignoring the gas term never overstates F (gap >= 0)")
expect_true(F_gap[0] <= F_gap[1] <= F_gap[2],
            name="the lost withdrawal grows as gas evolves",
            hint="Deeper below Pb, Rp - Rs widens and Bg grows.")

# 3) Eo strictly increases once Rs falls below Rsi (liberated-gas term grows).
expect_true(bool(np.all(np.diff(Eo) > 0)),
            name="Eo is strictly increasing below the bubble point")
