# Datasets

Every dataset in *Python for Oil & Gas* is **synthetic-but-physical** and generated
on demand, so the examples run offline and reproduce exactly. They are built from
real petrophysics (Archie's equation, hyperbolic decline, the density–neutron gas
effect), so a model learns the genuine relationships and degrades honestly when the
inputs do. The one exception is `production.csv`, a representative real-shaped field
export used in the Chapter 19 reserves project.

## Files

| File | What it is |
|---|---|
| `generators.py` | All the synthetic-data generators, as importable functions |
| `production.csv` | A 24-month, 4-well daily oil-production export (with the missing month, negative reading, and decimal-point spike a real export carries) |

## Generators

```python
from datasets import generators as G

logs   = G.make_log_dataset(seed=42)        # GR, RHOB, NPHI, RT + core porosity target
facies = G.make_facies_dataset(seed=11)     # the same logs + a hidden true facies label
well   = G.make_well("OD-001", seed=1)      # a full well: logs + facies + Archie Sw + net pay
field  = G.make_field(seed=11)              # a daily multi-well production-surveillance feed
kpis   = G.well_kpis(field)                  # surveillance scorecard per well
```

| Generator | Chapters | Produces |
|---|---|---|
| `make_log_dataset` | 16 | Wireline logs with core porosity as the regression target |
| `make_facies_dataset` | 17, 18 | The same logs with a hidden true facies label (4 rock types, rare gas pay) |
| `make_well` | 7, 19 | A depth-ordered well consistent with facies, porosity, and Archie water saturation |
| `make_field` + `well_kpis` + `downsample` | 20 | A daily surveillance feed with planted stale / decline / downtime problems |
| `hyperbolic`, `modified_hyperbolic` | 9, 19 | Arps decline forecasts (with a terminal-decline cap) |
| `archie_sw`, `stoiip_of` | 19 | Water saturation and volumetric STOIIP |

Every generator takes a `seed`, so any number quoted in the book reproduces exactly.

## Data dictionary

| Column | Unit | Typical range | Meaning |
|---|---|---|---|
| `DEPTH` | ft | 9000–9500 | measured depth |
| `GR` | API | 18–135 | gamma ray (shale indicator) |
| `RHOB` | g/cm3 | 1.95–2.75 | bulk density |
| `NPHI` | fraction | 0.05–0.45 | neutron porosity |
| `RT` | ohm-m | 0.2–2000 | deep resistivity (used on a log scale) |
| `oil_bopd` | bbl/day | 0–3000 | oil production rate |
| `facies` | class 0–3 | – | rock type (shale, sand, gas sand, siltstone) |
| `PHI_true` | fraction | 0.02–0.34 | porosity (regression target / ground truth) |
| `SW_true` | fraction | 0.12–1.0 | water saturation |

## Provenance and licensing

The synthetic generators are produced by code in this book and are free to use,
modify, and redistribute. `production.csv` is a representative, anonymized field
history shaped to mirror a genuine export; treat it as a realistic stand-in, not a
specific producing asset.
