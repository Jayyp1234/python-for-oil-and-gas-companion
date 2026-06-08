import matplotlib.pyplot as plt

ax = plt.gca()

# Each line should descend monotonically (declining production).
for i, line in enumerate(ax.lines[:5]):
    y = list(line.get_ydata())
    expect_true(y[0] > y[-1],
                name=f"line {i}: rate at month 0 > rate at month 35 (declining)")

# All five well names must appear in the legend handles.
legend = ax.get_legend()
labels = [t.get_text() for t in legend.get_texts()]
for name in ("OD-001", "OD-003", "OD-005", "OD-007", "OD-008"):
    expect_true(name in labels,
                name=f"legend contains {name}",
                hint="Use the well name as the label= on each ax.plot().")
