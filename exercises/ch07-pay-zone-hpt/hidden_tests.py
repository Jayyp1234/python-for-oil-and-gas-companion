import numpy as np

zones = pay_zones(logs, STEP_FT)
top, base, thick = zones[0]
st = zone_stats(logs, top, base)

# --- HPT must be the DEFINITION applied to this zone's own stats, not a
#     hardcoded number. Recompute from the returned phie/sw/thickness. ---
expect(st["hpt"], st["thickness_ft"] * st["phie"] * (1.0 - st["sw"]),
       tol={"abs": 1e-9}, name="hpt = thickness * phie * (1 - sw) (self-consistent)")

# --- Independent recompute of the pipeline + zone means from raw logs, so a
#     solution that fakes PHIE/SW or the means will diverge here. ---
gr = logs["GR"]
igr = (gr - gr.quantile(0.05)) / (gr.quantile(0.95) - gr.quantile(0.05))
vsh = igr.clip(0.0, 1.0)
phid = ((2.65 - logs["RHOB"]) / (2.65 - 1.0)).clip(0.0, 0.45)
phie = ((phid + logs["NPHI"]) / 2.0 * (1.0 - vsh)).clip(0.0, 0.40)
sw = np.where(phie > 0.01,
              ((0.81 * 0.04) / (phie ** 2.0 * logs["RT"])) ** 0.5, 1.0)
sw = np.clip(sw, 0.0, 1.0)

sel = (logs["DEPTH"] >= top) & (logs["DEPTH"] < base)
expect(st["phie"], float(phie[sel].mean()), tol={"abs": 1e-6},
       name="mean PHIE over the zone matches the pipeline")
expect(st["sw"], float(sw[sel].mean()), tol={"abs": 1e-6},
       name="mean SW over the zone matches Archie")

# --- Physical anchor: this zone's HPT must dominate any other passing sliver.
#     Lower min_thickness so the noise slivers reappear, then confirm the oil
#     sand still has the largest HPT by a wide margin. ---
fine = pay_zones(logs, STEP_FT, min_thickness_ft=0.0)
best_other = 0.0
for t, b, _th in fine:
    if abs(t - top) < 1e-6:
        continue
    best_other = max(best_other, zone_stats(logs, t, b)["hpt"])
expect_true(st["hpt"] > 100.0 * best_other,
            name="oil-sand HPT dwarfs every wet-sand sliver")

# --- pay_zones boundary convention: base = last_sample_depth + step. ---
last_pay_depth = float(logs["DEPTH"][sel].iloc[-1])
expect(base, last_pay_depth + STEP_FT, tol={"abs": 1e-9},
       name="base = deepest pay sample + step_ft")

# --- rank_zones is sorted by hpt descending and tags depths. ---
ranked = rank_zones(logs)
hpts = [z["hpt"] for z in ranked]
expect(hpts, sorted(hpts, reverse=True), name="rank_zones sorted by hpt desc")
expect_true("hpt" in ranked[0] and "top_ft" in ranked[0],
            name="ranked entries carry hpt and depth")

# --- The wet sands (7200-7400, 7700-7850) and shales are NOT booked as pay. ---
df = add_pipeline_columns(logs)
expect_true(bool(df["NET_PAY"].dtype == bool),
            name="NET_PAY is a boolean column")
wet = df[(df["DEPTH"] >= 7250) & (df["DEPTH"] < 7350)]
expect_true(wet["NET_PAY"].mean() < 0.20,
            name="upper wet sand mostly fails the Sw cutoff")
