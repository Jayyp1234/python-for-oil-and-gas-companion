import matplotlib.pyplot as plt

ax = plt.gca()

# axvline appears as a Line2D with constant x-data - count vertical reference lines.
vertical_lines = [
    line for line in ax.lines
    if len(set(line.get_xdata())) == 1
]
expect_true(len(vertical_lines) >= 2,
            name="at least 2 vertical reference lines (one per milestone)",
            hint="ax.axvline(month_100k, ...) and ax.axvline(month_250k, ...)")

# At least one milestone label text is on the axes
text_strings = [t.get_text() for t in ax.texts]
has_milestone_text = any("kSTB" in s or "100" in s or "250" in s for s in text_strings)
expect_true(has_milestone_text,
            name="at least one milestone label is annotated",
            hint="ax.text(month + 0.3, ..., '100 kSTB', rotation=90, ...)")

# Axis labels and title set
expect_true(len(ax.get_xlabel()) > 0, name="x-axis label set")
expect_true(len(ax.get_ylabel()) > 0, name="y-axis label set")
expect_true(len(ax.get_title()) > 0, name="title set")
