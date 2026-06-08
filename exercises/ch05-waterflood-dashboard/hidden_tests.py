import matplotlib.pyplot as plt

fig = plt.gcf()
axes = fig.get_axes()

# Find any axes with a horizontal reference line at y ≈ 0.90 (panel 2's economic limit).
def has_axhline_at(ax, target_y, tol=1e-3):
    for line in ax.lines:
        ydata = line.get_ydata()
        if len(ydata) >= 2 and len(set(ydata)) == 1 and abs(ydata[0] - target_y) < tol:
            return True
    return False

panel_with_limit_line = any(has_axhline_at(ax, 0.90) for ax in axes)
expect_true(panel_with_limit_line,
            name="some panel has a horizontal reference line at y=0.90",
            hint="Panel 2: ax.axhline(0.90, ...) marks the economic water-cut limit.")

# Detect the dual-y-axis panel by looking for any axes that share x-axis with another.
shared_x_pairs = 0
for i, a in enumerate(axes):
    for j, b in enumerate(axes):
        if i != j and a.get_shared_x_axes().joined(a, b):
            shared_x_pairs += 1
expect_true(shared_x_pairs >= 1,
            name="dual y-axis panel exists (twinx ties two axes together)",
            hint="In panel 1, call twin = axes[0,0].twinx() then plot the second series on twin.")

# Some axis must have at least 3 lines (panel 4: three injectors).
multi_line_axes = sum(1 for ax in axes if len(ax.lines) >= 3)
expect_true(multi_line_axes >= 1,
            name="at least one panel has ≥ 3 lines (the injector panel)",
            hint="Panel 4: plot inj_a, inj_b, inj_c on the same axis.")

# Every primary subplot has axis labels.
for i, ax in enumerate(axes[:4]):
    expect_true(len(ax.get_xlabel()) > 0 or len(ax.get_ylabel()) > 0,
                name=f"axes[{i}] has at least one axis label set")
