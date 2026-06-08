report = petrophysical_report(logs)

# The report carries every key the team lead expects.
_required = {"depth_range", "gr_endpoints", "net_pay_ft", "n2g",
             "pay_phie", "pay_sw", "pay_hpt", "quality"}
expect_true(_required.issubset(report.keys()),
            name="report has all required keys",
            hint="Return depth_range, gr_endpoints, net_pay_ft, n2g, "
                 "pay_phie, pay_sw, pay_hpt, quality.")

# Logged interval runs 7000 -> 7849.5 ft.
expect(report["depth_range"][0], 7000.0, tol={"abs": 1e-6}, name="depth top = 7000 ft")
expect(report["depth_range"][1], 7849.5, tol={"abs": 1e-6}, name="depth base = 7849.5 ft")

# GR endpoints come from the 5th/95th percentile, clean < shale.
gr_clean, gr_shale = report["gr_endpoints"]
expect_true(gr_clean < gr_shale,
            name="gr_endpoints ordered clean < shale",
            hint="gr_clean = GR.quantile(0.05), gr_shale = GR.quantile(0.95).")

# There is bookable pay, and net-to-gross is the pay fraction of 850 ft logged.
expect_true(report["net_pay_ft"] > 0, name="net pay is positive")
expect(report["net_pay_ft"], 233.5, tol={"abs": 0.5}, name="net pay ~233.5 ft")
expect(report["n2g"], 233.5 / 850.0, tol={"abs": 1e-4}, name="n2g = net_pay_ft / 850 ft")

# Clean oil sand: low Sw, healthy PHIE -> 'good'.
expect_true(report["pay_sw"] < 0.60, name="pay Sw below the 0.60 cutoff")
expect(report["quality"], "good", name="quality flag = 'good' for this clean oil pay")
