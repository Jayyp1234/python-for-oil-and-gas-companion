A multi-zone completion is described by a small JSON document: one record
per perforated interval. Completion data arrives as JSON constantly (from
the perforating contractor, the completion-design software, the well file),
so reading it back into Python and summarising it is an everyday task.

The starter parses this completion for **OD-003** into `completion`:

```json
{
  "well": "OD-003",
  "field": "OML 58",
  "zones": [
    {"formation": "E2.0 Sand", "top_ft": 9650,  "bottom_ft": 9710,  "shots_per_ft": 6,  "perm_md": 250, "skin": 2.5},
    {"formation": "E3.0 Sand", "top_ft": 9820,  "bottom_ft": 9905,  "shots_per_ft": 12, "perm_md": 480, "skin": 1.0},
    {"formation": "E5.0 Sand", "top_ft": 10120, "bottom_ft": 10155, "shots_per_ft": 6,  "perm_md": 120, "skin": 4.0}
  ]
}
```

Write four functions that operate on the `zones` list:

1. `net_pay_ft(zones)`: total perforated thickness (sum of `bottom_ft − top_ft`).
2. `total_perforations(zones)`: total shots fired: `thickness_ft × shots_per_ft`, summed.
3. `zone_flow_index(zone)`: a zone's relative flow capacity. A perforated
   zone flows in proportion to its **permeability-thickness** and inversely
   with its **skin** (near-wellbore damage). Use
   `perm_md × net_thickness_ft / (LN_RE_RW + skin)`, where `LN_RE_RW = 7.0`
   is a typical drainage term, held constant.
4. `flow_contribution(zones)`: a dict mapping each `formation` to its
   **percentage** of the total flow index (the percentages sum to 100).

This tells you which zone is actually carrying the well: a thick, clean,
high-perm zone can dominate flow even when the others add net pay.
