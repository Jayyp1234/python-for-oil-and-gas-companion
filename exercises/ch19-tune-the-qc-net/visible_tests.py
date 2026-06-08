# ── The function exists and reports a row for every swept contamination ──
expect_true(callable(qc_sweep), name="qc_sweep is a function")
expect_true(set(sweep.keys()) == {0.02, 0.04, 0.06, 0.1, 0.15},
            name="a sweep row for each of the five contamination settings",
            hint="sweep is keyed by round(float(c), 3) for each contamination.")

# ── All four faults are caught at EVERY setting (they are big magnitude faults) ──
for _c in (0.02, 0.04, 0.06, 0.1, 0.15):
    expect(sweep[_c]["faults_caught"], 4, tol={"abs": 0},
           name=f"c={_c}: all four injected faults caught",
           hint="A fault is caught if any of its rows is flagged.")

# ── False alarms climb steeply with contamination -- the precision cost ──
# Verified at seed=42 with IsolationForest(random_state=0).
expect(sweep[0.02]["false_alarms"], 0, tol={"abs": 0},
       name="c=0.02 wrongly quarantines 0 good samples")
expect(sweep[0.04]["false_alarms"], 6, tol={"abs": 0},
       name="c=0.04 wrongly quarantines 6 good samples")
expect(sweep[0.15]["false_alarms"], 52, tol={"abs": 0},
       name="c=0.15 wrongly quarantines 52 good samples -- for no extra catch",
       hint="Cranking contamination floods the petrophysicist with false alarms.")

# ── n_flag is set by contamination (~ c * n_samples) ─────────────────────
expect(sweep[0.02]["n_flag"], 9, tol={"abs": 0}, name="c=0.02 flags 9 of 420 samples")
expect(sweep[0.15]["n_flag"], 63, tol={"abs": 0}, name="c=0.15 flags 63 of 420 samples")

# ── The operating point: the LOWEST setting that already clears all faults ──
expect(lowest_c, 0.02, tol={"abs": 0},
       name="lowest contamination catching all four faults is 0.02",
       hint="lowest_c = min(c for c in sweep if sweep[c]['faults_caught'] == 4).")

# ── The lesson: false alarms rise monotonically while the catch is flat ──
_fas = [sweep[c]["false_alarms"] for c in (0.02, 0.04, 0.06, 0.1, 0.15)]
expect_true(all(b >= a for a, b in zip(_fas, _fas[1:])),
            name="false alarms never fall as contamination rises",
            hint="More aggressive quarantine = more good samples wrongly flagged.")
