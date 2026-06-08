Three appraisal wells on OML 58 each penetrated a different oil leg, and the
lab gave you three crudes: a **heavy 20° API**, a **medium 32° API**, and a
**light 45° API**. Same gas gravity (`gamma_g = 0.75`), same reservoir
temperature (`T_F = 180 °F`), and the same solution gas-oil ratio at the
bubble point (`Rs = 500 scf/STB`) for all three. The facilities team needs to
know how much pumping horsepower each barrel will cost, and viscosity is what
drives that.

You'll run the **Beggs-Robinson** viscosity correlation, which is a two-step
chain:

1. **Dead-oil (gas-free) viscosity** from API and temperature:
   `mu_od = beggs_robinson_dead_oil(T_F, API)`, in cp.
2. **Live-oil (gas-saturated) viscosity** by correcting the dead-oil value for
   the dissolved gas at the bubble point:
   `mu_l = beggs_robinson_live_oil(mu_od, Rs)`, in cp.

Both functions are embedded for you. Write **one** function:

- `viscosity_by_api(api_list, T_F, Rs)`: for each API in `api_list`, compute
  the dead-oil and live-oil viscosities and return a dict keyed by the API
  value:

  ```python
  {
      20: {"mu_dead_cp": ..., "mu_live_cp": ..., "reduction_pct": ...},
      32: {...},
      45: {...},
  }
  ```

  where `reduction_pct = (mu_dead_cp - mu_live_cp) / mu_dead_cp * 100`, the
  percentage of the dead-oil viscosity that the dissolved gas knocks out.

Then build the profile and store it:

```python
profile = viscosity_by_api([20, 32, 45], T_F=180.0, Rs=500.0)
```

**Optional plot:** make `mu_live_cp` vs API (one line, markers welcome).
Label the x-axis "API gravity (°API)" and the y-axis "Live oil viscosity (cp)"
so the heavy-to-light fall-off is obvious.

The physics you should see: the **heaviest crude (20° API) is the most
viscous**, both dead and live; dissolved gas always *cuts* viscosity, so
`mu_live_cp < mu_dead_cp` in every case; and the gap between the heavy barrel
and the light barrel is large; that 20° API oil costs far more to move.
