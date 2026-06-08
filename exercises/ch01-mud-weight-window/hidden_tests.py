# Even spacing across the whole schedule.
sched = list(mw_schedule)
step = (mw_max - mw_min) / 4
for i in range(5):
    expect(sched[i], mw_min + i * step, tol={"abs": 1e-6},
           name=f"mw_schedule[{i}] evenly spaced")

# Hydrostatic at mw_min recovers formation pressure; at mw_max recovers fracture.
expect(0.052 * mw_min * 8000, 3500.0, tol={"abs": 1e-6},
       name="mw_min produces formation pressure")
expect(0.052 * mw_max * 8000, 5200.0, tol={"abs": 1e-6},
       name="mw_max produces fracture pressure")
