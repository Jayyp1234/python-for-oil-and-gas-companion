# The report carries the four reconciliation keys.
_required = {"ooip", "eur_vol", "eur_dca", "ratio"}
expect_true(_required <= set(report),
            name="report has ooip, eur_vol, eur_dca, ratio")

# OOIP for the OD-009 block lands exactly on the textbook number.
expect(report["ooip"], 4189320.0, tol={"abs": 1.0},
       name="OOIP = 4,189,320 STB",
       hint="N = 7758 * 160 * 30 * 0.18 * (1 - 0.25) / 1.2")

# Volumetric EUR at RF = 0.15.
expect(report["eur_vol"], 628398.0, tol={"abs": 1.0},
       name="EUR_vol = 628,398 STB (OOIP * 0.15)")

# The DCA EUR carried in is reported untouched.
expect(report["eur_dca"], DCA_EUR_BBL, tol={"abs": 1e-6},
       name="eur_dca equals the DCA forecast (540,000 bbl)")

# Ratio = DCA / volumetric - here DCA sits about 14% below volumetric.
expect(report["ratio"], 540000.0 / 628398.0, tol={"rel": 1e-9},
       name="ratio = eur_dca / eur_vol")
expect_true(report["ratio"] < 1.0,
            name="DCA EUR is below the volumetric EUR (ratio < 1)",
            hint="A ratio under 1 hints the spacing unit overstates drainage "
                 "area or the assumed RF is optimistic.")
