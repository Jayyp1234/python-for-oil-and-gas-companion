expected_min = 3500 / (0.052 * 8000)
expected_max = 5200 / (0.052 * 8000)

expect(mw_min, expected_min, tol={"abs": 1e-6}, name="mw_min (ppg)",
       hint="Solve P = 0.052·MW·TVD for MW.")
expect(mw_max, expected_max, tol={"abs": 1e-6}, name="mw_max (ppg)")

sched = list(mw_schedule)
expect(len(sched), 5, name="mw_schedule length")
expect(sched[0],  mw_min, tol={"abs": 1e-6}, name="mw_schedule[0]")
expect(sched[-1], mw_max, tol={"abs": 1e-6}, name="mw_schedule[-1]")
