import numpy as np

# bo_curve returns one Bo per pressure.
expect(callable(bo_curve), True, name="bo_curve is a function")
_bo = np.asarray(bo_rb_stb, dtype=float)
expect(len(_bo), len(p_psia), name="bo_rb_stb has one value per pressure")

# Bo is maximized at (or right next to) the bubble point. The grid puts Pb on
# a node, so argmax should land on the pressure closest to Pb.
_i_max = int(np.argmax(_bo))
expect(float(p_psia[_i_max]), float(PB_PSIA), tol={"abs": 60.0},
       name="Bo peaks at the bubble point",
       hint="Below Pb Bo rises; above Pb it falls - so the max sits at Pb.")

# Below Pb: dropping pressure liberates gas, shrinking the oil -> Bo rises
# with P. Above Pb: compression -> Bo falls with P.
_below_mask = p_psia <= PB_PSIA
_above_mask = p_psia > PB_PSIA
expect_true(np.all(np.diff(_bo[_below_mask]) > 0),
            name="below Pb, Bo increases with pressure")
expect_true(np.all(np.diff(_bo[_above_mask]) < 0),
            name="above Pb, Bo decreases with pressure")

# Bubble point sanity for this OML 58 crude (~2900 psia).
expect(float(PB_PSIA), 2911.21, tol={"abs": 1.0},
       name="Pb of the OML 58 crude is ~2911 psia")
