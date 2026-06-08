The **formation pressure gradient** is the pore pressure divided by the
true vertical depth, expressed in psi/ft. The normal hydrostatic gradient
ranges from **0.433 psi/ft** (freshwater) to **0.465 psi/ft** (saltwater).
Gradients above 0.465 indicate an **overpressured** formation, one of the
most dangerous conditions in drilling, because the mud weight you'd
normally use is suddenly not enough to balance the pore pressure.

Write a function `pressure_gradient(pore_pressure_psi, tvd_ft)` that:

1. Computes the gradient in psi/ft.
2. Classifies the formation as one of:
   - `"Underpressured"` (< 0.433 psi/ft)
   - `"Normal"` (0.433 – 0.465 psi/ft, **inclusive**)
   - `"Overpressured"` (> 0.465 psi/ft)
3. **Returns a tuple** `(gradient, classification)`.

Test it with: (a) 4,200 psi at 10,000 ft, (b) 6,800 psi at 11,500 ft,
(c) 1,600 psi at 5,000 ft. For each, what would the classification mean
in practical drilling terms?
