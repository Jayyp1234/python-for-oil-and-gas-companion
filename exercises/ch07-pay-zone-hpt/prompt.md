Net pay (a footage count) tells you *how much* sand passes the cutoffs. It does
**not** tell you which interval to perforate first. On **OD-001** (OML 58) the
petrophysics pipeline has already flagged the net-pay samples; now the team
needs each continuous pay interval ranked by **hydrocarbon pore thickness**:

> HPT = thickness_ft × mean(PHIE) × mean(1 − SW)

HPT is footage discounted by how porous the rock is and how much of that pore
space holds hydrocarbon instead of water. A thick, clean, oil-filled sand wins;
a thin or wet streak loses. Wireline noise will throw up a few sub-foot slivers
that scrape past the Sw cutoff. Those are not pay, so you only book intervals
at or above a **minimum thickness**.

Three functions over the canonical log:

1. `add_pipeline_columns(logs)`: return a copy of `logs` with `VSHALE`,
   `PHIE`, `SW`, and a boolean `NET_PAY` column (use the correlations and base
   cutoffs from the chapter: Vsh < 0.40 **and** PHIE > 0.08 **and** SW < 0.60).

2. `pay_zones(logs, step_ft, min_thickness_ft=2.0)`: run the pipeline, then
   return a list of `(top_ft, base_ft, thickness_ft)` tuples, one per
   **continuous** run of `NET_PAY` samples, sorted by depth. A run that spans
   samples `i..j` has `top = DEPTH[i]`, `base = DEPTH[j] + step_ft`, and
   `thickness_ft = base − top`. Drop any interval thinner than
   `min_thickness_ft`.

3. `zone_stats(logs, top_ft, base_ft)`: for the samples with `top ≤ DEPTH <
   base`, return `{"thickness_ft", "phie", "sw", "hpt"}` where `phie` and `sw`
   are the means over those samples and `hpt = thickness × phie × (1 − sw)`.

4. `rank_zones(logs)`: return the `pay_zones` enriched with their stats as a
   list of dicts sorted by `hpt` **descending** (best zone first). With the
   canonical log there is exactly one bookable pay zone (~7400–7600 ft).
