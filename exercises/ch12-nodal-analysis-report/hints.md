# Hints

## Hint 1

Start with the easy scalars. Unpack the dict, then call the verified solver and
the closed-form IPR inverse:
```python
Pe, Pb, J = params['Pe'], params['Pb'], params['J']
Pwh, depth, tid = params['Pwh'], params['depth'], params['tubing_id']
q_op = find_operating_rate(Pe, Pb, J, Pwh, depth, tid)
pwf_op = composite_pwf(Pe, Pb, J, q_op)
drawdown = Pe - pwf_op
aof = J * (Pe - Pb) + J * Pb / 1.8     # composite absolute open flow
```
Do not re-derive `find_operating_rate` or the IPR. Use the embedded versions.

## Hint 2

For the sensitivity sweep, perturb ONE parameter at a time and re-run
`find_operating_rate`, keeping everything else at the base value. The cleanest
way is to copy `params`, overwrite one key, and pass the six values through:
```python
p_lo = dict(params); p_lo['Pe'] = Pe * 0.85
r_lo = find_operating_rate(p_lo['Pe'], p_lo['Pb'], p_lo['J'],
                           p_lo['Pwh'], p_lo['depth'], p_lo['tubing_id'])
```
The middle of each `(low, base, high)` triple is always the unperturbed `q_op`
you already computed; do not recompute it per parameter. For `tubing_id`, find
the index of the current size in `TUBING_SIZES` and step one slot down / up,
clamping at the ends of the ladder.

## Hint 3

The tornado swing is just the spread of each triple:
```python
tornado = {k: max(v) - min(v) for k, v in sensitivity.items()}
```
The recommendation is decided by which lever swings the rate the most:
```python
max_param = max(tornado, key=tornado.get)
recommendation = ('upsize tubing' if max_param == 'tubing_id'
                  else 'stimulate' if max_param == 'J'
                  else 'optimize wellhead/choke')
```
If a low-side variation makes `find_operating_rate` return `0.0` (the IPR and VLP
no longer cross inside the bracket, the well dies), that is a legitimate result:
it simply gives that parameter a large swing. Don't try to "fix" it. Finally
return the dict with all seven keys and set `report = nodal_report(BASE_PARAMS)`.
