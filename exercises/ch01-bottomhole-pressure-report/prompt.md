The **bottomhole pressure** (BHP) in a well is the sum of surface pressure
and the hydrostatic pressure of the mud column:

$$BHP = P_{surface} + 0.052 \times MW \times TVD$$

Calculate BHP for three drilling scenarios:

| Scenario           | Surface Pressure (psi) | Mud Weight (ppg) | TVD (ft) |
|--------------------|-----------------------:|-----------------:|---------:|
| Normal drilling    | 200                    | 10.0             | 8,000    |
| High-pressure zone | 500                    | 14.0             | 12,000   |
| Shallow well       | 100                    | 8.6              | 3,500    |

For each scenario, produce a dict with these exact keys:

- `name`: the scenario label
- `bhp`: total bottomhole pressure in psi
- `hydro`: the hydrostatic component in psi
- `hydro_pct`: percentage of BHP coming from hydrostatic pressure alone

Store the three dicts **in the order shown above** in a list called
`scenarios`.

> **Think about it:** in which scenario does surface pressure matter most
> *relative* to total BHP, and why? When would a drilling engineer choose
> to deliberately apply surface pressure rather than rely on the mud column
> alone?
