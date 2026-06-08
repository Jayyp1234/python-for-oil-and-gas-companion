import numpy as np

# Both detectors exist and are callable.
expect_true(callable(flatline_recall_rolling) and callable(flatline_recall_isoforest),
            name="both detector functions are defined",
            hint="Define flatline_recall_rolling(...) and flatline_recall_isoforest(...).")

# ── The contextual detector CATCHES the stuck-tool flatline ──────────────
# A short trailing-window std collapses to ~0 once the window sits fully
# inside the constant interval, so most flatlined depths get flagged.
expect(flatline_recall_rollingstd, 0.75, tol={"abs": 0.05},
       name="rolling-std detector catches the flatline (recall ~0.75)",
       hint="a short trailing-window std drops to ~0 inside a stuck interval")

# ── The magnitude detector MISSES it almost entirely ────────────────────
# Every flatlined point sits at a perfectly normal NPHI value, so the forest
# has nothing of the wrong magnitude to isolate.
expect(flatline_recall_iso, 0.0, tol={"abs": 0.1},
       name="IsolationForest misses the flatline (recall ~0)",
       hint="each flatlined point sits at a perfectly normal value")

# ── The whole lesson: contextual beats magnitude here ───────────────────
expect_true(flatline_recall_rollingstd > flatline_recall_iso,
            name="contextual detector beats the magnitude detector here",
            hint="rolling variance sees 'stopped moving'; the forest only sees 'wrong size'.")
