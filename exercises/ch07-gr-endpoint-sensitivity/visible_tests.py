import numpy as np

# 1. vshale_linear matches the formula on a hand-built array.
_gr = np.array([20.0, 40.0, 60.0, 110.0, 150.0])
_expected = np.clip((_gr - 40.0) / (110.0 - 40.0), 0.0, 1.0)
expect_true(
    np.allclose(vshale_linear(_gr, 40.0, 110.0), _expected, atol=1e-9),
    name="vshale_linear matches (GR - clean)/(shale - clean), clipped",
    hint="IGR = (gr - gr_clean)/(gr_shale - gr_clean), then clip to [0, 1]",
)

# Endpoints are clamped: GR below clean -> 0, above shale -> 1.
expect(float(vshale_linear(20.0, 40.0, 110.0)), 0.0, tol={"abs": 1e-9},
       name="clean GR clips Vsh to 0")
expect(float(vshale_linear(150.0, 40.0, 110.0)), 1.0, tol={"abs": 1e-9},
       name="shale GR clips Vsh to 1")

# 2. Percentile endpoints land in the sand / shale bands. On this log the
#    0.05/0.95 quantiles reach into the noisy tails: clean ~ 29 GAPI (clean
#    oil-pay sand) and shale ~ 112 GAPI (shale baseline).
gr_clean, gr_shale = gr_endpoints(logs["GR"])
expect_true(25.0 <= gr_clean <= 40.0,
            name="percentile clean endpoint in the clean-sand band (~29 GAPI)",
            hint="gr_endpoints returns the 0.05 quantile of GR as clean")
expect_true(105.0 <= gr_shale <= 115.0,
            name="percentile shale endpoint in the shale band (~112 GAPI)",
            hint="gr_endpoints returns the 0.95 quantile of GR as shale")

# 3. Endpoint choice swings net sand: percentile vs a tighter 30/65 pair.
#    The tighter shale endpoint pulls the Vsh cutoff down into the sand GR
#    distribution, so fewer feet pass - less net sand.
net_pct = net_sand_ft(logs, gr_clean, gr_shale)
net_man = net_sand_ft(logs, 30.0, 65.0)
expect_true(net_pct != net_man,
            name="net sand differs between percentile and 30/65 endpoints",
            hint="A tighter shale endpoint moves Vsh across the cutoff")
expect_true(net_man < net_pct,
            name="tighter 30/65 endpoints give LESS net sand",
            hint="Lower shale endpoint -> higher Vsh -> more feet fail the cutoff")
