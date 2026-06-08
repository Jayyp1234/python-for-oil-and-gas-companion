# Hints

## Hint 1

The job has two stages. **First**, size each well's flowline; **then**, size the
one central compressor. Loop the wells in order. For each well you need the
cheapest pipe that still gets the gas to the header, so walk the candidate list
`DIAMETERS = [4, 6, 8, 10, 12, 16]` from smallest to largest and stop at the
first `D` whose capacity meets the rate:

```python
for D in DIAMETERS:
    cap = weymouth(w['whp'], header_psia, D, w['L'], gamma_g, T_F, Z_avg)
    if cap >= w['q']:
        chosen = D
        break
```

Note the pressures: the well flows **from** its wellhead pressure (`P1 = whp`)
**down to** the common `header_psia` (`P2`). Stop at the first adequate `D`:
do not keep going, or you'll oversize.

## Hint 2

While you loop, accumulate the total rate: `q_total += w['q']`. After the loop,
`q_total` is just the sum of every well's `q`. Then size the station once on the
commingled stream; it boosts everything from the low header pressure up to the
transmission pressure:

```python
station = compression_power(q_total, header_psia, transmission_psia,
                            T_F, Z_avg, gamma_g)
```

`compression_power` returns a dict; `station['Total HP']` is the number you
want for `'total_hp'`.

## Hint 3

Assemble and return the dict, then call it and expose the variables:

```python
return {'diameters': diameters, 'q_total': q_total,
        'station': station, 'total_hp': station['Total HP']}

gd        = gathering_design(WELLS, HEADER_PSIA, TRANSMISSION_PSIA, T_F, Z_AVG, GAMMA_G)
q_total   = gd['q_total']      # 55.0 MMscf/d
total_hp  = gd['total_hp']     # ~4773 hp
diameters = gd['diameters']    # [6, 8, 6, 8]
```

Sanity check: `q_total` is exactly `55.0`, the diameters come out `[6, 8, 6, 8]`
(the 22 MMscf/d / 8-mile well needs the same 8-inch line as the 15 MMscf/d /
5-mile well, both bigger than the easy 8 MMscf/d well's 6-inch line), and the
station needs about `4773` hp at a single compression stage (ratio
1000/250 = 4.0). If a diameter looks too small, you're not meeting capacity; if
they're all 16-inch, you forgot to `break` at the first adequate size.
