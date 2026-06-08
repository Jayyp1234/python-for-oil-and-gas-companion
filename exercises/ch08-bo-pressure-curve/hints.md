# Hints

## Hint 1

`Bo` has two stories. Below `Pb`, dropping pressure pulls gas out of solution
and the oil shrinks, so model the dissolved gas as `Rs(P) = Rs_at_Pb*(P/Pb)`
and push it through `standing_Bo`. Above `Pb`, every scf is already dissolved,
so the only thing left to do is squeeze the liquid:
`Bo = Bo_pb * exp(-c_o*(P - Pb))`. Compute `Pb` and `Bo_pb` **once** at the top
of `bo_curve` using the embedded correlations.

## Hint 2

`np.where(P_array <= Pb, bo_saturated, bo_undersaturated)` picks the right
branch element-wise: compute *both* full arrays first, then select. Convert
`P_array` with `np.asarray(P_array, dtype=float)` so list inputs work too.
Because the supplied `p_psia` grid lands a point exactly on `Pb`, your curve's
maximum will sit right at the bubble point.

## Hint 3

For the plot, one `ax.plot(p_psia, bo_rb_stb)` draws the curve; then
`ax.axvline(PB_PSIA, ls="--")` drops the vertical bubble-point marker. That
axvline counts as a second `Line2D`, which is what the grader checks for.
Finish with `ax.set_xlabel("Pressure (psia)")`,
`ax.set_ylabel("Bo (RB/STB)")`, a title, and `plt.show()`.
