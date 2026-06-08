## Exercise 12.10: Full Nodal Analysis Report

Build a complete nodal analysis for a well of your choosing (use realistic parameters from any basin). Your report should include: the IPR curve with model selection justified, the TPR curve for the installed tubing, the operating point, a sensitivity analysis with tornado chart, and a recommendation for whether the well should be stimulated, upsized, or put on artificial lift. Format the output as a report that a production engineer could review.

---

This is the capstone for the chapter: tie the whole nodal-analysis stack
together into a single automated **well report**. You get the verified IPR +
Beggs-Brill VLP + `find_operating_rate` machinery embedded for you. **Do not
modify the physics.** Your job is to orchestrate it: find the operating point,
run a one-at-a-time sensitivity sweep, build the tornado swings, and emit a
data-driven recommendation an engineer can act on.

The well is the OML producer from Exercise 12.6, embedded as `BASE_PARAMS`:

```python
BASE_PARAMS = {'Pe': 4000.0, 'Pb': 2800.0, 'J': 7.0,
               'Pwh': 250.0, 'depth': 8500.0, 'tubing_id': 2.441}
```

The standard tubing-ID ladder (inches) is embedded as
`TUBING_SIZES = [1.995, 2.441, 2.992, 3.476, 3.958]`.

Write `nodal_report(params)` taking a dict with keys
`Pe, Pb, J, Pwh, depth, tubing_id` and returning a dict with EXACTLY these keys:

- `'q_op'`: base operating rate from `find_operating_rate(Pe, Pb, J, Pwh, depth, tubing_id)`.
- `'pwf_op'`: the flowing bottomhole pressure at `q_op`, evaluated from the
  **composite-IPR closed-form inverse** (linear above `Pb`, Vogel below, the same
  `ipr` branch `find_operating_rate` uses internally). A helper
  `composite_pwf(Pe, Pb, J, q)` is provided.
- `'drawdown'`: `Pe - pwf_op`.
- `'aof'`: composite-IPR absolute open flow `J*(Pe - Pb) + J*Pb/1.8`.
- `'sensitivity'`: a dict mapping each of `'Pe'`, `'J'`, `'Pwh'`, `'tubing_id'`
  to a tuple `(low_rate, base_rate, high_rate)`, each found by re-running
  `find_operating_rate` with that ONE parameter varied:
  - `Pe`: -15% / base / +15%  (`Pe*0.85`, `Pe`, `Pe*1.15`)
  - `J`:  -30% / base / +30%  (`J*0.70`, `J`, `J*1.30`)
  - `Pwh`: `max(Pwh-100, 50)` / base / `Pwh+100`  (clamp the low side at 50 psi)
  - `tubing_id`: next-smaller size / base / next-larger size from `TUBING_SIZES`
    (find the index of the current size; step one slot down / up, clamped at the
    ends of the ladder). The MIDDLE entry of every tuple must be the unperturbed
    `q_op`.
- `'tornado'`: a dict mapping each of those four params to its swing
  `max(triple) - min(triple)`.
- `'recommendation'`: a string chosen by which param has the LARGEST tornado swing:
  `'upsize tubing'` if `tubing_id` wins, `'stimulate'` if `J` wins, otherwise
  `'optimize wellhead/choke'`.

Then run the driver (already wired in the starter):

```python
report = nodal_report(BASE_PARAMS)
q_op = float(report['q_op'])
aof = float(report['aof'])
recommendation = report['recommendation']
```

The tests read the names `composite_ipr`, `find_operating_rate`, `nodal_report`,
`report`, `q_op`, `aof`, and `recommendation`. For the base well, `q_op` comes
out near **4119.9 STB/d** and `aof` is exactly **19288.9 STB/d**
(`7*1200 + 7*2800/1.8`).

> **Think about it:** a barrel can never flow above the absolute open flow, so
> `q_op` must stay below `aof`. The recommendation must be *honest*; it has to
> name the lever that actually moves the rate most, recomputed from the tornado
> swings, not a guess. If a low-side variation makes the well die
> (`find_operating_rate` returns `0.0` because the IPR and VLP no longer
> intersect inside the bracket), that is a real diagnosis, not a bug. It simply
> means that parameter has a large swing.
