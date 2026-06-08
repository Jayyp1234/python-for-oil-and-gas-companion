# Hints

## Hint 1

Read the text with `pd.read_csv(io.StringIO(csv_text))`. A `StringIO`
wrapper lets `read_csv` treat the string as if it were a file.

## Hint 2

Loop over `df.columns`; for any column where `"date" in col.lower()`,
reassign `df[col] = pd.to_datetime(df[col])`. Then `return df.ffill()` to
carry the last good value forward into each gap.

## Hint 3

For the report, read the **raw** frame separately (before filling) so you
can count `raw.isna().sum().sum()` as `missing_before`. The cleaned frame's
same count is `missing_after` (0). Wrap the counts in `int(...)` so the dict
holds plain Python ints.
