# Hints

## Hint 1

Walk the file line by line. Track which **section** you're in by watching
for lines that start with `~`: `~V`, `~W`, `~C`, `~A`. Within a section,
the parsing rules are different.

## Hint 2

For `~W` (well info) and `~C` (curve info), every line has the shape
`MNEMONIC.UNIT  value : description`. Split on the first `:` to drop the
description, then on the first `.` to get the mnemonic name, then read
whatever's left as the value.

## Hint 3

The `~A` data section starts with a single header line listing column
names (`DEPTH GR RT`), then numeric rows. You can detect the header by
trying `float()` on the tokens. If any of them fail, you're on the
header line; skip it.

## Hint 4

For statistics, **filter out null values first** (`v != null_value`),
then compute `min`, `max`, `mean` on the remaining values. Return `None`
for those three when every value in a curve was null. `n_null` is the
count of the filtered values.

## Hint 5

The list of curve mnemonics excludes the depth column. Either skip the
first declared curve (the depth column is always first) or filter out
mnemonics that are `"DEPT"` or `"DEPTH"`.
