# Hints

## Hint 1

The gradient is just `pore_pressure_psi / tvd_ft`; no constant needed
because both are already in the right units.

## Hint 2

Use an `if` / `elif` / `else` ladder. The boundaries 0.433 and 0.465 are
**inclusive** for the Normal bucket: `<` on the low side, `<=` on the high
side. Order matters: check `< 0.433` first, then `<= 0.465`, then else.

## Hint 3

Return both values as a tuple: `return gradient, classification`. The
caller can unpack with `g, c = pressure_gradient(...)`.

## Hint 4

Reference values for the three test cases: 4200/10000 = 0.420
(Underpressured); 6800/11500 ≈ 0.591 (Overpressured); 1600/5000 = 0.320
(Underpressured).
