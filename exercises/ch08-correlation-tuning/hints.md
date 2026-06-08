# Hints

## Hint 1

Start with `predicted_pb`. It just calls the embedded `standing_bubble_point`
once per `Rs` and collects the results into a NumPy array:
`np.array([standing_bubble_point(rs, gamma_g, T_F, API) for rs in rs_list])`.
Check that the values climb with `Rs`; a higher solution GOR means a higher
bubble point.

## Hint 2

The tuning factor is the *average* of the per-point ratios, not a least-squares
fit: build `predicted = predicted_pb(...)`, then
`C = float(np.mean(pb_measured / predicted))`. Because Standing reads low for
this crude, `C` comes out a little above 1. For `mean_abs_error`, convert both
sides to arrays and return `float(np.mean(np.abs(pb_measured - pb_model)))`.

## Hint 3

Wire up the stored values exactly as named:
`predicted = predicted_pb(rs_scf_stb, gamma_g, T_F, API)`,
`C = tuning_factor(rs_scf_stb, pb_measured, gamma_g, T_F, API)`,
`mae_uncorrected = mean_abs_error(pb_measured, predicted)`, and
`mae_corrected = mean_abs_error(pb_measured, C * predicted)`. The grader checks
that `mae_corrected < mae_uncorrected`, because multiplying the low Standing numbers by
`C ≈ 1.12` lifts them onto the lab data and roughly halves the error.
