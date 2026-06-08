The oil formation volume factor `Bo` tells you how many reservoir barrels each
stock-tank barrel occupies downhole, the number that turns OOIP into a tank
gauge. For a saturated, **black-oil** reservoir `Bo` does something that trips
up every junior engineer the first time they see it: it does **not** keep
rising as pressure climbs. It **peaks at the bubble point** `Pb` and then bends
back down.

The physics is a tale of two regimes for an OML 58 crude
(`API = 35`, `gamma_g = 0.70`, `T_F = 200 °F`, `Rs_at_Pb = 650 scf/STB`):

- **Below `Pb` (saturated):** drop the pressure and gas comes out of solution.
  Less dissolved gas means a smaller, denser oil; `Bo` *falls*. Model the
  dissolved gas as a linear ramp `Rs(P) = Rs_at_Pb * (P / Pb)` and feed it to
  Standing: `Bo = standing_Bo(Rs(P), gamma_g, gamma_o, T_F)`.
- **Above `Pb` (undersaturated):** all the gas is already dissolved, so adding
  pressure just *compresses* the liquid, so `Bo` shrinks slowly with oil
  compressibility `c_o = 1.0e-5 /psi`:
  `Bo = Bo_pb * exp(-c_o * (P - Pb))`, where `Bo_pb` is `Bo` evaluated right at
  `Pb`. The result: `Bo` is **maximized at `Pb`**.

Use the embedded `api_to_sg`, `standing_bubble_point`, and `standing_Bo`
correlations (already in the starter). Then build:

1. `bo_curve(P_array, API, gamma_g, T_F, Rs_at_Pb)`: return a NumPy array of
   `Bo` for each pressure in `P_array`, applying the saturated branch where
   `P <= Pb` and the undersaturated branch where `P > Pb`. Compute
   `gamma_o = api_to_sg(API)` and `Pb = standing_bubble_point(...)` inside.
2. A matplotlib figure of `Bo` (y) vs `P` (x) using the supplied pressure grid
   `p_psia` (which deliberately includes `Pb` itself), with axis labels, a
   title, **and a vertical `axvline` at `Pb`** marking the bubble point.

> **Think about it:** a reservoir produced from above `Pb` shows `Bo` *rising*
> as you draw it down, right up until you cross the bubble point and free gas
> appears. Why does that single inflection dominate material-balance and
> surface-facility design?
