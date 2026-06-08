Every well log you'll ever work with arrives as a **LAS file** (Log ASCII
Standard), the petroleum industry's interchange format since 1989. The
chapter built one from scratch so you'd see the structure. Now write the
inverse: a function that *reads* a LAS file and returns a structured
summary you could put on a one-page well report.

A LAS file has the shape:

```
~VERSION INFORMATION
VERS.   2.0 : CWLS LOG ASCII STANDARD
WRAP.    NO : ONE LINE PER DEPTH STEP

~WELL INFORMATION
STRT.FT   9000.00 : START DEPTH
STOP.FT   9500.00 : STOP DEPTH
STEP.FT      1.00 : STEP
NULL.    -999.25  : NULL VALUE
WELL.   Oso-Deep 003 : WELL NAME
FLD.    OML 58       : FIELD

~CURVE INFORMATION
DEPT.FT       : 1  DEPTH
GR.GAPI       : 2  GAMMA RAY
RT.OHMM       : 3  DEEP RESISTIVITY

~A   DEPTH      GR        RT
   9000.00    35.21    44.5
   9001.00    36.04    43.9
   ...
```

Write `las_summary(text)` that takes the **contents of a LAS file as a
string** and returns a dict with these exact keys:

- `well`: the value from the `WELL.` line (e.g. `"Oso-Deep 003"`)
- `field`: the value from the `FLD.` line (e.g. `"OML 58"`)
- `start_ft`: the start depth as a float
- `stop_ft`: the stop depth as a float
- `step_ft`: the step as a float
- `null_value`: the null-value sentinel as a float (e.g. `-999.25`)
- `curves`: a list of curve mnemonics in declared order, **excluding
  the depth column** (so for the example above, `["GR", "RT"]`)
- `stats`: a dict mapping each curve mnemonic to its own dict
  `{"min", "max", "mean", "n_null"}` computed across all data rows.
  Treat any value equal to `null_value` as null and **exclude it from
  min/max/mean** but count it in `n_null`.

The data section starts at the line beginning with `~A`. The header line
that follows tells you the column order; subsequent non-blank lines hold
the data.
