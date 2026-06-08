# Hints

## Hint 1

`df = lasio.read(io.StringIO(las_text)).df()` gives a depth-indexed frame
with `-999.25` already `NaN`. The fraction null per curve is
`df.isna().mean()`; drop the columns where that exceeds 0.50.

## Hint 2

Count NaN before and after interpolating to learn how many you filled:
`n_before - n_after`. Use `df.interpolate(method="linear", limit=3,
limit_area="inside")` so you only fill short interior gaps, never extrapolate
off the ends.

## Hint 3

Move depth out of the index with `df.reset_index().rename(columns={"DEPT":
"DEPTH_FT"})`, then `df["DEPTH_M"] = df["DEPTH_FT"] * 0.3048`. Build the
summary dict from the values you tracked along the way.
