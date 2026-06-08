# Hints

## Hint 1

Each conversion is a single multiplication; no imports needed. Keep the
factors as floats.

## Hint 2

For API → SG compute `141.5 / (35 + 131.5)`. Notice the parentheses.

## Hint 3

Reference values you should land near: `p_kpa ≈ 33094.8`,
`depth_m ≈ 2804.16`, `vol_m3 ≈ 2384.80`, `rho_kgm3 ≈ 1389.98`,
`sg ≈ 0.8498`.

## Hint 4

For the bonus, just invert the API → SG formula:
`api_back = 141.5 / sg - 131.5`. The round-trip should return the
original 35 within rounding tolerance.
