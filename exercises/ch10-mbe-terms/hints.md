# Hints

## Hint 1

`mbe_terms` is mostly plumbing: call the pre-written `calculate_mbe_terms(...)`
with the OD-014 arrays in the exact order of its signature
(`P, Np, Gp, Wp, Bo, Bg, Rs, Bw, Boi, Bgi, Rsi, Swi, cw, cf, Pi`). It hands back
six values: `F, Eo, Eg, Efw, Rp, dP`. You only need the first four. Pack them
into `return {"F": F, "Eo": Eo, "Eg": Eg, "Efw": Efw}`.

## Hint 2

Trust the undersaturated physics, don't fight it. Because every pressure is
above the bubble point, `Rs == Rsi == 600`, so `(Rsi - Rs)*Bg == 0` and
`Eo` collapses to `Bo - Boi`. Since `Bo` *rises* as pressure drops (the oil
expands), `Eo` comes out positive and increasing, and that is correct, not a bug.
For the same reason `Rp == Rs`, so the gas term in `F` vanishes and `F` equals
`Np*Bo` exactly. Don't hardcode the arrays; the hidden tests recompute every
term from the raw inputs.

## Hint 3

`dominant_drive_term(Eo, Efw)` only looks at the *last* element of each array:
`return "Eo" if Eo[-1] >= Efw[-1] else "Efw"`. For OD-014, `Eo[-1] ≈ 0.0157`
RB/STB while `Efw[-1] ≈ 0.0096` RB/STB, so oil expansion wins and you return
`"Eo"`. Finally wire it up: `terms = mbe_terms()` and
`drive = dominant_drive_term(terms["Eo"], terms["Efw"])`.
