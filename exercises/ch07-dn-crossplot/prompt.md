The **density-neutron crossplot** is how a petrophysicist reads lithology
and porosity at a glance. Density porosity (PHID) goes on the x-axis,
neutron porosity (NPHI) on the y-axis, and every depth sample becomes a
dot coloured by how shaly it is (VSHALE). Clean sand plots near the **1:1
line** where PHID ≈ NPHI; shale pulls points up and to the left
(high NPHI, low PHID), and gas pulls them the other way (crossover).

You're looking at the OD-003 log over OML 58. Write
`make_crossplot(logs)` that:

1. **Adds two columns** to `logs` (modify the frame in place, or work on
   a copy you return (the grader reads `logs` after you call it):
   - `PHID = (2.65 - RHOB) / 1.65`, clipped to `[0, 0.45]`
     (matrix density 2.65 g/cc, fluid 1.0 g/cc).
   - `VSHALE` from the linear gamma-ray index, using
     `gr_clean = logs["GR"].quantile(0.05)` and
     `gr_shale = logs["GR"].quantile(0.95)`:
     `IGR = (GR - gr_clean) / (gr_shale - gr_clean)`, then clip to `[0, 1]`.
2. **Builds and returns a matplotlib `Figure`** with a scatter:
   `x=PHID`, `y=NPHI`, `c=VSHALE` (a colourmap), plus a **1:1 reference
   line** (`ax.plot`), an x-label, a y-label, and a title.

Return the `Figure` object. The grader inspects the axes; it never
diffs pixels, so colours and styling are up to you as long as the
artists are there.
