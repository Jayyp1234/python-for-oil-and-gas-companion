Before you analyse a well log, you inspect it. The header tells you the
well, the field, the depth range, and which curves you actually have, all
before you trust a single number. The starter holds a real-shape LAS file
for **OD-007** (a shale–sand–shale sequence) as `LAS_TEXT`. Note one
resistivity reading is the LAS null value `-999.25`, and `lasio` turns that
into `NaN` when it builds the DataFrame, which is exactly what you want.

Write three functions (read the file with `lasio.read(io.StringIO(LAS_TEXT))`):

1. `header_info(las)`: a dict with `well`, `field`, `start_ft`, `stop_ft`,
   and `step_ft` pulled from the well section
   (`las.well.WELL.value`, `las.well.FLD.value`, `STRT`, `STOP`, `STEP`).
2. `curve_mnemonics(las)`: the list of curve mnemonics
   (`[c.mnemonic for c in las.curves]`), including the depth curve.
3. `curve_stats(las)`: from `las.df()`, return
   `{mnemonic: {"min": ..., "max": ..., "mean": ...}}` for each data curve.
   Because `lasio` already mapped `-999.25` → `NaN`, the stats skip the null
   automatically (that's why you never compute statistics on raw LAS data
   without null handling first).

The point: the header and a stats pass are the 30-second sanity check every
petrophysicist runs before doing any real work on a log.
