## Exercise 22.3: Weight the Rubric for a Real Employer
The rubric weights (`real_data` and `states_decision` at 25 each) reflect what *most* reviewers value. Pick a specific kind of employer (a service company, an operator's subsurface team, a software vendor) and re-weight the rubric for what they would actually prioritise. Re-score the same project under both weightings. Does the project that looks "hireable" to one look that way to the other, and what does that tell you about tailoring a portfolio?

---

The default rubric reflects what *most* reviewers value. A specific employer
weights things differently -- a software vendor cares far more about tests and
reproducibility than about a real dataset. This exercise shows that the same
project can be "hireable" to one and not the other, which is the whole argument
for tailoring a portfolio.

Write **one function** and define **one custom rubric**:

```python
def score_project(project, rubric):
    """Return {'score': sum of met weights, 'hireable': score >= 80}."""
```

**Exact procedure:** `score = sum(rubric[k] for k in rubric if project.get(k))`;
`hireable = score >= 80`. Define `VENDOR` -- a software-vendor rubric that weights
`has_tests` and `reproducible` at 30 each, `states_decision` and `has_readme` at
15 each, and `real_data` at 10 (it sums to 100). At module level, score the
provided `PROJECT` under both `DEFAULT` and `VENDOR`.

Expose: `score_project`, `VENDOR`, `default_result = score_project(PROJECT, DEFAULT)`, `vendor_result = score_project(PROJECT, VENDOR)`.

> **Think about it:** the provided project clears the default bar but not the
> vendor's. Nothing about the project changed -- only who is reading it. What does
> that tell you about sending the same repo to every employer?
