import lasio
import io
import numpy as np
import pandas as pd

result = evaluate_las(LAS_TEXT)

# The LAS well name was carried through.
expect(result["well"], "OD-007", name="well == OD-007")

# DEPT + four log curves -> df.df() carries the 4 logs.
expect(result["n_curves"], 4, name="four log curves (GR, RT, RHOB, NPHI)")

# The single oil-pay sand is the only net pay: 12 samples * 5.0 ft.
expect(result["net_pay_ft"], 60.0, tol={"abs": 1e-6},
       name="net pay = 60 ft (oil sand only)")

# Net pay is hydrocarbon-bearing: mean Sw well below the 0.60 cutoff.
expect_true(result["sw_pay"] < 0.60, name="pay Sw < 0.60 cutoff")
