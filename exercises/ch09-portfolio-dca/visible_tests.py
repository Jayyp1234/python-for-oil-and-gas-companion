import numpy as np

# The portfolio holds all 20 OML 58 wells.
expect(len(WELLS), 20, name="portfolio has 20 wells")
expect_true(isinstance(result, dict), name="result is a dict")
expect(len(result["summary"]), 20, name="summary has one row per well")

# Each summary row carries the four fit keys plus the well name.
_required = {"qi_bopd", "di_per_month", "b_factor", "eur_bbl", "name"}
expect_true(all(_required <= set(row) for row in result["summary"]),
            name="every summary row has qi_bopd, di_per_month, b_factor, eur_bbl, name")

# Summary preserves input order (OD-001 first).
expect(result["summary"][0]["name"], "OD-001",
       name="summary keeps input order (OD-001 first)")

# Well 0 is noise-free hyperbolic with b = 0.40 - the fit recovers it.
_w0 = auto_dca(WELLS[0]["t_months"], WELLS[0]["q_bopd"])
expect(_w0["qi_bopd"], 1000.0, tol={"rel": 0.02}, name="well 0 fitted qi_bopd ≈ 1000")
expect(_w0["di_per_month"], 0.08, tol={"rel": 0.02}, name="well 0 fitted di_per_month ≈ 0.08")
expect(_w0["b_factor"], 0.40, tol={"rel": 0.02}, name="well 0 fitted b_factor ≈ 0.40")
expect_true(0.0 < _w0["b_factor"] < 1.0,
            name="well 0 b_factor is in (0, 1)",
            hint="Hyperbolic EUR only converges for b < 1 - bound the fit.")

# Total field EUR equals the sum of the per-well EURs.
_sum_eur = sum(row["eur_bbl"] for row in result["summary"])
expect(result["total_eur_bbl"], _sum_eur, tol={"rel": 1e-6},
       name="total_eur_bbl equals the sum of per-well eur_bbl")
expect_true(result["total_eur_bbl"] > 0.0, name="total field EUR is positive")

# Ranking is the wells sorted by EUR, descending.
_ranked = [row["eur_bbl"] for row in result["ranking"]]
expect_true(all(a >= b for a, b in zip(_ranked, _ranked[1:])),
            name="ranking is sorted by eur_bbl descending",
            hint="sorted(summary, key=lambda r: r['eur_bbl'], reverse=True)")

# A figure with two panels (EUR bar chart + b-factor histogram) exists.
import matplotlib.pyplot as plt
expect_true(len(plt.get_fignums()) >= 1, name="a figure was created")
_axes = plt.gcf().get_axes()
expect_true(len(_axes) >= 2, name="figure has at least 2 panels (bar + histogram)")
