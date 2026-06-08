Three rigs are bidding on the same well. Each proposes a different mud
system, with these candidate weights:

- **8.5 ppg**: light water-based mud
- **10.5 ppg**: standard
- **14.0 ppg**: high-density invert emulsion

The drilling engineer wants a single chart comparing the static hydrostatic
pressure each option would generate from surface to **12,000 ft TVD** so they
can pick the right system for the expected formation pressure.

Build the comparison:

1. Create `depths`, a NumPy array of **13** evenly spaced depths from 0 to
   12,000 ft (so each step is 1,000 ft).
2. Compute three pressure profiles using $P = 0.052 \times MW \times TVD$:
   - `pressure_8_5` for MW = 8.5 ppg
   - `pressure_10_5` for MW = 10.5 ppg
   - `pressure_14_0` for MW = 14.0 ppg
3. Plot all three on a single chart. Depth must be on the **y-axis with the
   axis inverted** (petroleum convention, depth increases downward) and
   pressure on the x-axis.
4. Label both axes, give the chart a title, and include a **legend** that
   identifies each mud weight.

> **Think about it:** at 10,000 ft, the spread between the lightest and
> heaviest options is over 2,800 psi. Why would a drilling engineer ever
> choose the heavier option if the lighter one is already enough to control
> the formation?
