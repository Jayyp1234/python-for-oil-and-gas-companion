Geologists track **formation tops**: the depth at which each formation is
first encountered in each well. The natural structure is a dictionary of
dictionaries: each well maps to `{formation: top_depth_ft}`. The starter
gives you four OML 58 wells. Note that **OD-007 never reached the E3000
sand**; its dict simply omits that key.

Write three functions:

1. `wells_with_formation(db, formation)`: the names of all wells that
   penetrated a given formation.
2. `average_top_depth(db, formation)`: the mean top depth of a formation
   across the wells that have it (skip wells that don't).
3. `formation_at_depth(db, well, depth_ft)`: which formation you are in at
   a given depth in a given well: the formation with the **deepest top that
   is still at or above** `depth_ft`. Return `None` if `depth_ft` is
   shallower than the first formation top.

Then draw a **correlation chart**: formation top depth on the y-axis (with
depth increasing **downward**, invert the axis), wells along the x-axis,
one line connecting each formation across the wells. This side-by-side top
correlation is one of the most common pictures in subsurface geology.
