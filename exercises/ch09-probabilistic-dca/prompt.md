## Exercise 9.10: Real Data Challenge
Download production data for a real well from a public database (the North Dakota Industrial Commission publishes monthly production for every well in the state at [dmr.nd.gov](https://www.dmr.nd.gov/oilgas/)). Clean the data, fit Arps models, generate a probabilistic forecast, and report P10/P50/P90 EUR. Document your assumptions and present your results as a one-page technical summary suitable for a reserves review meeting.

---

A single decline fit gives you one EUR number. A reserves review wants the
**uncertainty**: how good, how likely, how bad. You handle that by sweeping the
uncertain Arps inputs (`qi_bopd`, `di_per_month`, `b_factor`) across plausible
ranges, computing an EUR for each combination, and reading **percentiles** off
the resulting distribution of EURs.

You are booking reserves for well **OD-014** on **OML 58**. An ensemble of
**200 deterministic EUR realizations** (in barrels) has already been computed
for you on a parameter grid and stored in `EUR_SAMPLES`; treat it as your raw
sample of equally-likely outcomes.

## The exceedance convention (read this carefully)

Reserves people quote EUR with the **exceedance** convention, where the *number*
is the probability the true EUR is **at least** that big:

| Label | Meaning | How to read it off the sample |
|-------|---------|-------------------------------|
| **P90** | 90% chance the EUR **exceeds** this: the **conservative / proved** estimate | the **10th** percentile of the samples |
| **P50** | 50% chance: the **median** | the **50th** percentile |
| **P10** | only 10% chance: the **optimistic** estimate | the **90th** percentile |

Because a higher exceedance probability means a *lower* EUR threshold, the
ordering is always **P90 < P50 < P10**. The percentile index is `100 - P`: P90
maps to `np.percentile(samples, 10)`, P10 maps to `np.percentile(samples, 90)`.

## What to build

Write **`p_values(eur_samples)` → dict** that returns the three reserves numbers
using the exceedance convention above:

| key   | value                              |
|-------|------------------------------------|
| `p90` | `np.percentile(eur_samples, 10)`   |
| `p50` | `np.percentile(eur_samples, 50)`   |
| `p10` | `np.percentile(eur_samples, 90)`   |

Each value should be a plain `float`. Then call it on `EUR_SAMPLES` and store
the result in `result`.

Sanity check your output: `result["p90"] < result["p50"] < result["p10"]`, and
`result["p50"]` should sit right at the median of `EUR_SAMPLES`.
