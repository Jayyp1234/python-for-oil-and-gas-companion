# Hints

## Hint 1

Read the file once: `las = lasio.read(io.StringIO(LAS_TEXT))`. Header items
live under `las.well`, e.g. `las.well.WELL.value`, `las.well.FLD.value`,
`las.well.STRT.value`. Wrap the depth values in `float(...)`.

## Hint 2

`las.curves` is a list of curve objects; each has a `.mnemonic`. A list
comprehension gives you all the names at once.

## Hint 3

`las.df()` returns a DataFrame indexed by depth with one column per data
curve. Loop `df.columns` and build the `{min, max, mean}` dict per column;
`df[col].min()/.max()/.mean()` already ignore the `NaN` that lasio created
from the `-999.25` null.
