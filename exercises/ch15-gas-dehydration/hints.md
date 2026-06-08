# Hints

## Hint 1

Dehydration duty is just bookkeeping on water content. The verified
`water_content(T_F, P_psia)` already gives you the saturated water a sweet gas
holds (lb/MMscf) at any temperature and pressure; you never re-derive it. You
call it twice: once at the inlet condition, once at the dew-point spec.

## Hint 2

Both reads happen at the **same operating pressure** `P_psia`. The only thing
that changes between the two calls is the temperature:
```python
W_in  = water_content(T_inlet_F, P_psia)     # gas comes in saturated and warm
W_out = water_content(T_dewpoint_F, P_psia)  # cold spec -> much less water
W_removed = W_in - W_out                      # what the contactor must strip
```

## Hint 3

Return a dict with exactly those three keys and call it once:
```python
return {"W_in": W_in, "W_out": W_out, "W_removed": W_removed}
...
dh = dehydration(T_INLET_F, P_PSIA, T_DEWPOINT_F)
w_in, w_out, w_removed = dh["W_in"], dh["W_out"], dh["W_removed"]
```
Sanity check: at 100°F / 1000 psia `w_in` is about `57` lb/MMscf, the −10°F dew
point leaves about `3` lb/MMscf, so you remove roughly `54` lb/MMscf. If `W_out`
came out larger than `W_in`, you swapped the inlet and dew-point temperatures.
