## Exercise 15.8: Gas Gathering System
Design a gas gathering system for four wells producing 10, 15, 8, and 22 MMscf/d at wellhead pressures of 400, 350, 300, and 450 psia respectively. All wells feed into a central compressor station via pipelines of varying lengths (2, 5, 3, and 8 miles). Size each pipeline and calculate the compressor power needed to boost the gas to 1,000 psia for transmission.

---

You'll design the full gathering system for an OML cluster: pick the smallest
commercial pipe that meets each well's duty, then size the central compressor
that boosts the commingled stream into the transmission line. Two verified
chapter functions are embedded for you; **do not modify or re-derive them**:

- `weymouth(P1, P2, D_in, L_miles, gamma_g, T_avg_F, Z_avg, E=0.92)` returns a
  line's capacity in **MMscf/day**.
- `compression_power(q_mmscfd, P_suction, P_discharge, T_suction_F, Z_avg, gamma_g, ...)`
  returns a dict with `"Total HP"`, `"Stages"`, `"Overall ratio"`, etc.

Write **`gathering_design(wells, header_psia, transmission_psia, T_F, Z_avg, gamma_g)`**
where `wells` is a list of dicts, each `{'q': MMscf/d, 'whp': wellhead psia, 'L': miles}`.

For each well, in list order:

1. **Size the flowline.** Search the commercial candidates
   `DIAMETERS = [4, 6, 8, 10, 12, 16]` (inches) and pick the **smallest** `D`
   such that `weymouth(whp, header_psia, D, L, gamma_g, T_F, Z_avg) >= q`. That
   is, the cheapest pipe whose Weymouth capacity meets the well's rate when it
   flows from its wellhead pressure down to the common gathering `header_psia`.

Then:

2. Sum every well's `q` into **`q_total`** (MMscf/d).
3. Size the station: call
   `compression_power(q_total, header_psia, transmission_psia, T_F, Z_avg, gamma_g)`
   this boosts the gathered gas from the low header pressure up to the
   transmission pressure.

Return a dict with **exactly** these keys:

- `'diameters'`: the list of chosen `D` per well, **same order** as `wells`.
- `'q_total'`: total gathered rate (MMscf/d).
- `'station'`: the full `compression_power` result dict.
- `'total_hp'`: `station['Total HP']`.

Embedded constants from the book exercise:

```python
WELLS = [{'q': 10.0, 'whp': 400.0, 'L': 2.0},
         {'q': 15.0, 'whp': 350.0, 'L': 5.0},
         {'q':  8.0, 'whp': 300.0, 'L': 3.0},
         {'q': 22.0, 'whp': 450.0, 'L': 8.0}]
HEADER_PSIA       = 250.0
TRANSMISSION_PSIA = 1000.0
T_F               = 80.0
Z_AVG             = 0.95
GAMMA_G           = 0.65
```

Finally, call it and expose the variables the tests read:

```python
gd        = gathering_design(WELLS, HEADER_PSIA, TRANSMISSION_PSIA, T_F, Z_AVG, GAMMA_G)
q_total   = gd['q_total']
total_hp  = gd['total_hp']
diameters = gd['diameters']
```

> **Think about it:** the longer or higher-rate a well's duty, the bigger the
> pipe it needs, so the 22 MMscf/d well on 8 miles should never call for a
> *smaller* line than the 8 MMscf/d well on 3 miles. And because the station
> only sees the **commingled** `q_total`, its horsepower scales linearly with
> total throughput: double the gathered gas, double the HP. Pick the *minimum*
> adequate diameter; oversizing every line passes the capacity test but wastes
> millions in steel.
