A well's casing program is a sequence of strings of pipe of decreasing diameter,
each set at a planned depth. Once each casing is **in the ground, it cannot
be moved**; the data describing it is permanent. That makes a tuple the
right container.

Build the casing program as a list of tuples in this exact field order:
`(name, od_in, weight_lb_ft, grade, setting_depth_ft)`.

| Casing       | OD (in) | Weight (lb/ft) | Grade  | Setting depth (ft) |
|--------------|--------:|---------------:|--------|-------------------:|
| Conductor    | 36      | 192            | X-52   | 500                |
| Surface      | 20      | 94             | K-55   | 2,800              |
| Intermediate | 13.375  | 68             | L-80   | 6,500              |
| Production   | 9.625   | 47             | L-80   | 9,800              |
| Liner        | 7       | 29             | P-110  | 12,400             |

Then write `casing_at_depth(depth_ft)` that returns the **name** of the
casing string set at or above a given depth (i.e. the *deepest* string
whose setting depth is ≥ the target depth. (At 4,000 ft, the next casing
above you is the Intermediate at 6,500 ft.)
