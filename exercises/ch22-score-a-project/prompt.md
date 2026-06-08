## Exercise 22.2: Score, Then Fix, a Project
Take one of your own notebooks (or a Chapter 19 capstone) and score it with `score_project`, being honest about each criterion. For every missing point, write the *one concrete change* that would earn it, and notice how many are documentation and reproducibility, not modelling. Re-score after imagining those fixes: how much did the score rise for how little modelling work?

---

A reviewer skims a portfolio repo in ninety seconds. This exercise scores a
project the way they do and -- more usefully -- tells you the single highest-value
thing to fix next.

The reviewer `RUBRIC` is embedded under a **do-not-edit** banner. Write **two
functions**:

```python
def score_project(project, rubric=RUBRIC):
    """Sum the weights of the criteria the project meets; list what's missing.
    Returns {'score', 'missing', 'hireable'} where hireable means score >= 80."""

def biggest_gap(project, rubric=RUBRIC):
    """The missing criterion with the LARGEST weight -- the best next fix (or None)."""
```

**Exact procedure:** `score` is the sum of `rubric[k]` for every criterion `k`
the project has (`project.get(k)` truthy); `missing` lists the rest; `hireable`
is `score >= 80`. `biggest_gap` returns `max(missing, key=lambda k: rubric[k])`,
or `None` if nothing is missing.

At module level, score the provided `MY_PROJECT` and find its biggest gap.

Expose: `score_project`, `biggest_gap`, `result = score_project(MY_PROJECT)`, `next_fix = biggest_gap(MY_PROJECT)`.

> **Think about it:** the highest-value fix is almost never "a better model" -- it
> is usually `states_decision` or `reproducible`, the things worth the most points
> that notebooks skip. How many points would your project gain from a README and a
> sentence about the decision, versus from a fancier algorithm?
