import numpy as np

# ── Independent recompute of one well's EUR from its own fitted params ────
# Don't trust the reported eur_bbl: recompute it with the SAME eur_hyperbolic
# from the row's fitted (qi, Di, b) so a hardcoded EUR cannot pass.
_row5 = result["summary"][5]
expect(_row5["name"], "OD-006", name="summary row 5 is OD-006")
# eur_hyperbolic returns bopd*months; the reported eur_bbl is in barrels,
# so scale the recompute by days/month (30.44) on the reference side too.
_eur5_ref = float(eur_hyperbolic(_row5["qi_bopd"], _row5["di_per_month"],
                                 _row5["b_factor"], 20.0) * 30.44)
expect(_row5["eur_bbl"], _eur5_ref, tol={"rel": 1e-6},
       name="OD-006 eur_bbl matches eur_hyperbolic(qi, Di, b, 20)*30.44 recompute")

# ── Noise-free fit recovers the TRUE generating params (every well) ───────
# True params: qi=1000+50i, Di=0.08+0.004i, b=min(0.4+0.02i, 0.95).
for i, row in enumerate(result["summary"]):
    _qi_t = 1000.0 + 50.0 * i
    _di_t = 0.08 + 0.004 * i
    _b_t = min(0.4 + 0.02 * i, 0.95)
    expect(row["qi_bopd"], _qi_t, tol={"rel": 0.02},
           name=f"well {i} fitted qi_bopd recovers {_qi_t:.0f}")
    expect(row["di_per_month"], _di_t, tol={"rel": 0.02},
           name=f"well {i} fitted di_per_month recovers {_di_t:.4f}")
    expect(row["b_factor"], _b_t, tol={"rel": 0.02},
           name=f"well {i} fitted b_factor recovers {_b_t:.2f}")
    expect_true(0.0 < row["b_factor"] < 1.0,
                name=f"well {i} b_factor stays in (0, 1)")
    expect_true(row["eur_bbl"] > 0.0, name=f"well {i} eur_bbl is positive")

# ── total_eur_bbl is the exact sum of the ranking too (order-independent) ─
_sum_rank = float(sum(row["eur_bbl"] for row in result["ranking"]))
expect(result["total_eur_bbl"], _sum_rank, tol={"rel": 1e-6},
       name="total_eur_bbl equals the sum over the ranking")
expect(len(result["ranking"]), 20, name="ranking holds all 20 wells")

# ── Ranking is a permutation of the summary (same wells, just reordered) ──
expect_true(sorted(r["name"] for r in result["ranking"]) ==
            sorted(r["name"] for r in result["summary"]),
            name="ranking contains exactly the summary wells")
_ranked_eur = [row["eur_bbl"] for row in result["ranking"]]
expect_true(all(a >= b for a, b in zip(_ranked_eur, _ranked_eur[1:])),
            name="ranking eur_bbl is monotonically non-increasing")
expect(result["ranking"][0]["eur_bbl"], max(_ranked_eur), tol={"rel": 1e-9},
       name="ranking[0] holds the largest eur_bbl")

# ── Fresh well NOT in the portfolio: auto_dca recovers its true params ────
# qi=1700, Di=0.11, b=0.55 - independent of WELLS, defeats memoized output.
_t = np.arange(36, dtype=float)
_qi_f, _di_f, _b_f = 1700.0, 0.11, 0.55
_q_f = arps_hyperbolic(_t, _qi_f, _di_f, _b_f)
_fit = auto_dca(_t, _q_f, 20.0)
expect(_fit["qi_bopd"], _qi_f, tol={"rel": 0.02}, name="fresh well fitted qi_bopd ≈ 1700")
expect(_fit["di_per_month"], _di_f, tol={"rel": 0.02}, name="fresh well fitted di_per_month ≈ 0.11")
expect(_fit["b_factor"], _b_f, tol={"rel": 0.02}, name="fresh well fitted b_factor ≈ 0.55")
_eur_f_ref = float(eur_hyperbolic(_fit["qi_bopd"], _fit["di_per_month"],
                                  _fit["b_factor"], 20.0) * 30.44)
expect(_fit["eur_bbl"], _eur_f_ref, tol={"rel": 1e-6},
       name="fresh well eur_bbl matches eur_hyperbolic*30.44 recompute")

# ── Physical anchor: a lower abandonment rate yields a higher EUR ─────────
# Same fresh well, drop q_abandon 20 -> 5 bopd: more recoverable barrels.
_fit_low = auto_dca(_t, _q_f, 5.0)
expect_true(_fit_low["eur_bbl"] > _fit["eur_bbl"],
            name="lower abandonment rate gives a higher EUR",
            hint="EUR integrates production down to q_abandon - a lower cutoff captures more.")
