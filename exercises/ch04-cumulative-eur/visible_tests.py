import numpy as np

ref_cum = float(np.trapz(
    [1000, 860, 740, 640, 560, 490, 430, 380, 335, 295, 260, 230, 200],
    [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360],
))
expect(float(cum_stb), ref_cum, tol={"abs": 1e-6},
       name="cum_stb matches np.trapz reference",
       hint="np.trapz(q_bopd, t_days) - note the argument order: y first, then x.")

ref_slope, ref_intercept = np.polyfit(
    [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360],
    np.log([1000, 860, 740, 640, 560, 490, 430, 380, 335, 295, 260, 230, 200]),
    1,
)
expect(float(Di_per_day), -float(ref_slope), tol={"abs": 1e-6},
       name="Di_per_day = -slope of ln(q) vs t",
       hint="Linear regression: slope, intercept = np.polyfit(t, ln(q), 1). Di = -slope.")

ref_qi = float(np.exp(ref_intercept))
ref_eur = (ref_qi - 30) / -float(ref_slope)
expect(float(eur_stb), ref_eur, tol={"rel": 1e-4},
       name="eur_stb = (qi - 30) / Di_per_day")
