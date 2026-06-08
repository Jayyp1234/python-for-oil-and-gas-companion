import numpy as np

t_days = np.array([0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360])
q_bopd = np.array([1000, 860, 740, 640, 560, 490, 430, 380, 335, 295, 260, 230, 200])

# 1. trapezoidal cumulative
cum_stb = None

# 2. fit q(t) = qi * exp(-Di * t) → linear regression on ln(q) vs t
Di_per_day = None

# 3. EUR with q_econ = 30 bopd
eur_stb = None
