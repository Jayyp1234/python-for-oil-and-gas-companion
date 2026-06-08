## Exercise 19.5: Find the Real Underperformer
In Project 3, change well E's formation hardness to match well D's (make it a hard hole too) and re-rank. Does E stay the worst once it is no longer the easiest hole? Then add a seventh well of your own design that is *fast but in soft rock*: where does it rank raw vs. difficulty-normalised, and what does that teach about benchmarking new crews?

---

The fastest way to teach a drilling crew the wrong lesson is to rank them by raw
cost-per-foot: the team that drilled the deepest, hardest hole looks worst, and
the team that drilled a shallow, soft one slowly looks fine. Project 3's fix was
to **divide difficulty out first**, then rank what is left: the part the crew
actually controls.

The six-well `SPEC` and the `DAYRATE` are in the **do-not-edit** block. Each well
is `(id, TD, hardness, efficiency, npt)`. Write **one function**:

```python
def benchmark(spec):
    '''Cost-benchmark wells two ways and name the worst by each measure.
    Returns (rows, raw_worst, norm_worst).'''
```

**Exact procedure** (mirror the chapter):

1. For each well, `rop = 110 / hard * eff`; `days = (td / rop / 24) / (1 - npt)`;
   `cost = days * DAYRATE`.
2. `rows[wid] = {'cpf': cost / td, 'cpf_norm': (cost / td) / hard, 'cost': cost}`
   `cpf` is raw cost-per-foot, `cpf_norm` divides hardness back out.
3. `raw_worst` = the well with the highest `cpf`; `norm_worst` = the well with the
   highest `cpf_norm` (use `max(rows, key=...)`).
4. `return rows, raw_worst, norm_worst`.

Then call it once at module level into the names the tests read:

```python
rows, raw_worst, norm_worst = benchmark(SPEC)
```

> **Think about it:** raw cost-per-foot flags well **B**, but B only looks bad
> because it drilled the second-deepest, second-hardest hole. Divide difficulty
> out and the real laggard is well **E**: a *shallow* hole drilled at 70%
> efficiency with 52% non-productive time. If you re-ran this after making E's
> rock as hard as the deepest well's, would E still be the underperformer? And
> what does that tell you about which number to put in the lessons-learned report?
