import numpy as np

# visc_by_api covers the whole screening fan as a dict.
expect_true(isinstance(visc_by_api, dict),
            name="visc_by_api is a dict")
expect(sorted(visc_by_api.keys()), [10, 15, 20, 25, 30, 35, 40],
       name="visc_by_api keys are the full API fan")

# Heavy end is genuinely viscous, light end is thin.
expect_true(visc_by_api[10] > 90.0,
            name="10 API tar is extremely viscous (> 90 cp)",
            hint="At 150 F the 10 API crude sits right against the 100 cp wall.")
expect_true(visc_by_api[40] < 5.0,
            name="40 API light end is under 5 cp")

# Viscosity falls monotonically as the oil gets lighter.
_mus = [visc_by_api[a] for a in [10, 15, 20, 25, 30, 35, 40]]
expect_true(all(_mus[i] > _mus[i + 1] for i in range(len(_mus) - 1)),
            name="mu_od decreases as API increases",
            hint="Lighter oil is thinner -- the dict values should be strictly decreasing.")

# The 50 cp cold-flow limit screens out the 10 API tar (~97 cp) but
# lets the 15 API crude (~37 cp) through, so the answer is 15.
expect(pumpable_api, 15,
       name="heaviest crude under the 50 cp limit is 15 API")
