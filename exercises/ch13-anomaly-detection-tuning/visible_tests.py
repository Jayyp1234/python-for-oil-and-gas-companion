import numpy as np

# ── The detector functions exist ─────────────────────────────────────────
expect_true(callable(count_flags), name="count_flags is a function")
expect_true(callable(tp_fp), name="tp_fp is a function")

# ── Chapter setting: 14-day window, 2-sigma flags exactly 15 points ──────
# Integer count -> exact equality is correct (no tolerance needed).
expect(flags_14_2, 15,
       name="14-day window, 2-sigma flags 15 points (chapter setting)",
       hint="Wrap the series in pd.Series and use .rolling(14).mean()/.std().")

# ── A shorter, looser window catches fewer of THIS particular fault ──────
expect(flags_7_2, 4,
       name="7-day window, 2-sigma flags 4 points",
       hint="A short window adapts fast, so the new baseline looks 'normal' sooner.")

# ── True / false positive split at the chapter setting ───────────────────
expect(tp_14_2, 7,
       name="14/2.0: 7 true positives (flags at index >= 200)",
       hint="True positives fall in the injected-drop region (index >= 200).")
expect(fp_14_2, 8,
       name="14/2.0: 8 false positives (flags at index < 200)",
       hint="False positives are noise flags upstream of the fault (index < 200).")

# ── Partition sanity: every flag is either a TP or an FP, nothing else ───
expect_true(tp_14_2 + fp_14_2 == flags_14_2,
            name="true positives + false positives = total flags (partition)")
