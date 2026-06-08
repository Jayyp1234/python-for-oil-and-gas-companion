# Hints

## Hint 1

The whole calculation is one line of NumPy. The shape of the answer is
`np.where(condition, value_if_true, value_if_false)`.

## Hint 2

`pressures <= P_b` is itself a boolean NumPy array, element-wise. Use
that as the condition.

## Hint 3

The two branches:
- *if true* (undersaturated, P ≤ P_b): `1.0 + 0.00012 * (P_b - pressures)`
- *if false* (above bubble point): `1.0`

`np.where` selects element-wise from each branch using the condition.

## Hint 4

Reference values you should land on:
`[1.12, 1.06, 1.00, 1.00, 1.00]`.
