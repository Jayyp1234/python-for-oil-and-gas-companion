# Hints

## Hint 1

Two new columns first, then the plot. Density porosity is
`(2.65 - RHOB) / 1.65` (matrix 2.65 g/cc, fluid 1.0 g/cc), clipped to
`[0, 0.45]`. `VSHALE` is the linear gamma-ray index clipped to `[0, 1]`.

## Hint 2

For `VSHALE`, take the clean and shale GR endpoints from the data itself:
`gr_clean = logs["GR"].quantile(0.05)` and
`gr_shale = logs["GR"].quantile(0.95)`. Then
`IGR = (GR - gr_clean) / (gr_shale - gr_clean)` and
`np.clip(IGR, 0, 1)`.

## Hint 3

```python
fig, ax = plt.subplots(figsize=(6, 6))
sc = ax.scatter(logs["PHID"], logs["NPHI"], c=logs["VSHALE"], cmap="viridis", s=12)
ax.plot([0, 0.45], [0, 0.45], "k--", label="1:1")   # reference line
ax.set_xlabel("Density porosity PHID (v/v)")
ax.set_ylabel("Neutron porosity NPHI (v/v)")
ax.set_title("OD-003 density-neutron crossplot")
return fig
```

`x=PHID`, `y=NPHI`; don't swap them. Return the `Figure`, not the axes.
