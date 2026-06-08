# Hints

## Hint 1

"Active drilling" is one boolean mask combining three conditions with `&`:
```python
mask = (df["ROP (ft/hr)"] > rop_min) & (df["WOB (klbf)"] > wob_min) & (df["RPM"] > rpm_min)
```
Wrap each comparison in parentheses; pandas needs them around `&`. Use the
defaults `rop_min=0.0`, `wob_min=5.0`, `rpm_min=30.0` straight from the book.

## Hint 2

Return the masked rows, then derive everything else from that filtered frame:
```python
def filter_active_drilling(df, rop_min=0.0, wob_min=5.0, rpm_min=30.0):
    mask = (df["ROP (ft/hr)"] > rop_min) & (df["WOB (klbf)"] > wob_min) & (df["RPM"] > rpm_min)
    return df[mask]

def active_fraction(df, **kw):
    return 100.0 * len(filter_active_drilling(df, **kw)) / len(df)
```
Use strict `>` everywhere. A circulating row logged at exactly `WOB = 5.0`
or a connection row at exactly `RPM = 30` must be dropped, not kept. Passing
`**kw` through means a custom `rop_min=` still works.

## Hint 3

Then build the four output variables and sanity-check them:
```python
active_df  = filter_active_drilling(raw_log)
n_active   = int(len(active_df))     # 180
n_total    = int(len(raw_log))       # 240
active_pct = active_fraction(raw_log)  # 75.0
```
`active_pct` should land on `75.0`: three quarters of the log is real drilling,
and the missing 25% is the tripping, circulating, and connection rows you just
removed. If you see `100.0`, your filter let the non-drilling rows through
(check the strict `>` and the column names exactly as written).
