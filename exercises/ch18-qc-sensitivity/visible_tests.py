import numpy as np

# qc_sensitivity exists and the module-level outputs were produced.
expect_true(callable(qc_sensitivity), name="qc_sensitivity is a function")
expect_true(recalls is not None and precisions is not None,
            name="module-level recalls/precisions were assigned",
            hint="Call qc_sensitivity(3) and unpack into recalls, precisions, smallest_safe_contamination.")

# ── One recall + one precision per contamination setting ─────────────────
expect_true(len(recalls) == 5 and len(precisions) == 5,
            name="one recall/precision per contamination",
            hint="Append a float per c in the (0.02, 0.05, 0.08, 0.11, 0.15) grid.")

# ── Gentle end: cautious detector, near-perfect precision, low recall ────
expect(recalls[0], 0.238, tol={"abs": 0.03},
       name="at c=0.02 recall is low (~0.24) -- too cautious",
       hint="With contamination 0.02 the forest flags very few feet, so it misses most damage.")
expect(precisions[0], 1.0, tol={"abs": 1e-9},
       name="at c=0.02 precision is perfect (no false alarms)",
       hint="The few feet it does flag are all genuinely bad.")

# ── Middle: recall jumps as contamination rises ─────────────────────────
expect(recalls[2], 0.952, tol={"abs": 0.03},
       name="at c=0.08 recall jumps to ~0.95",
       hint="contamination 0.08 catches almost every injected fault.")

# ── Aggressive end: catch everything, but precision pays for it ─────────
expect(recalls[-1], 1.0, tol={"abs": 1e-9},
       name="at c=0.15 every fault is caught",
       hint="The most aggressive setting reaches recall 1.0.")
expect(precisions[-1], 0.583, tol={"abs": 0.03},
       name="at c=0.15 precision falls to ~0.58 (false alarms)",
       hint="Flagging more feet sweeps in good ones -- false alarms cost precision.")

# ── The decision: gentlest contamination that catches >= 90% ────────────
expect(smallest_safe_contamination, 0.08, tol={"abs": 1e-9},
       name="gentlest contamination reaching recall>=0.9 is 0.08",
       hint="0.08 is the smallest grid value whose recall clears 0.9.")
