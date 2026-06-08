import matplotlib.pyplot as plt

# tornado covers exactly the four parameters under study.
_required = {"cf", "cw", "swi", "boi"}
expect_true(_required <= set(tornado),
            name="tornado has cf, cw, swi, boi",
            hint="sensitivity() returns one entry per parameter.")

# Each entry is a (N_low, N_high, swing) triple with swing = |high - low|.
for _k in _required:
    _lo, _hi, _sw = tornado[_k]
    expect(_sw, abs(_hi - _lo), tol={"rel": 1e-9},
           name=f"{_k}: swing = abs(N_high - N_low)")

# Recomputing OOIP at the BASE inputs lands on the canonical ~50 MMSTB.
expect(ooip_for_params(CF, CW, SWI, BOI), 50_000_000.0, tol={"rel": 0.01},
       name="base-case OOIP ~= 50,000,000 STB",
       hint="Drop the t=0 row, then ooip_through_origin(Eo + Efw, F).")

# Rock compressibility cf carries the widest swing on this dataset.
_widest = max(tornado, key=lambda k: tornado[k][2])
expect(_widest, "cf",
       name="cf has the largest swing",
       hint="A +/-20% error in cf moves OOIP more than any other input here.")

# The tornado chart draws one horizontal bar per parameter.
_ax = plt.gcf().get_axes()[0]
expect_true(len(_ax.patches) >= 4,
            name="four horizontal bars present (one per parameter)",
            hint="ax.barh(i, width=high-low, left=min(low,high)) per param.")
