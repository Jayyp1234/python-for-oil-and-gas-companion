# characterize returns a dict with all six required keys.
_keys = {"gamma_o", "pb_psia", "bo_at_pb", "mu_at_pb",
         "state", "undersaturation_psi"}
expect_true(isinstance(report, dict) and _keys.issubset(report.keys()),
            name="report has all six characterization keys",
            hint="Return gamma_o, pb_psia, bo_at_pb, mu_at_pb, state, "
                 "undersaturation_psi.")

# Oil specific gravity straight from API (medium crude -> ~0.88).
expect(report["gamma_o"], 141.5 / (29.0 + 131.5), tol={"abs": 1e-6},
       name="gamma_o = api_to_sg(29)")

# Standing bubble point for this fluid lands around 2330 psia.
expect(report["pb_psia"], 2329.49400, tol={"abs": 1e-2},
       name="pb_psia ~ 2329 psia (Standing)")

# Pi = 4800 > Pb, so the reservoir is undersaturated with a positive cushion.
expect(report["state"], "undersaturated",
       name="reservoir is undersaturated (Pi > Pb)")
expect_true(report["undersaturation_psi"] > 0.0,
            name="undersaturation_psi is a positive cushion")
expect(discovery_state, "undersaturated",
       name="discovery_state pulled from report")

# A medium live oil: Bo > 1 RB/STB and a finite positive viscosity.
expect_true(report["bo_at_pb"] > 1.0,
            name="bo_at_pb > 1 RB/STB (oil swells with dissolved gas)")
expect_true(report["mu_at_pb"] > 0.0,
            name="mu_at_pb is a positive viscosity (cp)")
