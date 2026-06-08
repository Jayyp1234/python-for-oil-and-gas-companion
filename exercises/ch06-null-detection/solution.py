import lasio
import io
import pandas as pd

LAS_TEXT = """~VERSION INFORMATION
 VERS.   2.0 : CWLS LOG ASCII STANDARD - VERSION 2.0
 WRAP.   NO  : ONE LINE PER DEPTH STEP
~WELL INFORMATION
 WELL.  OD-009 : Well Name
 FLD.   OML 58 : Field Name
 NULL.  -999.2500 : NULL VALUE
~CURVE INFORMATION
 DEPT.FT   : Depth
 GR  .GAPI : Gamma Ray
 RT  .OHMM : Deep Resistivity
 RHOB.G/CC : Bulk Density
 NPHI.V/V  : Neutron Porosity
~A  DEPT       GR       RT       RHOB     NPHI
 9100.000   85.0     3.0      2.45   -999.25
 9100.500   90.0     2.5      2.48   -999.25
 9101.000   45.0    20.0      2.31     0.16
 9101.500   40.0  -999.25     2.29     0.14
 9102.000   38.0    28.0      2.28   -999.25
 9102.500   42.0    22.0      2.30     0.15
 9103.000   88.0     2.2      2.47   -999.25
 9103.500   92.0     2.0      2.49     0.30
 9104.000   44.0    18.0      2.32     0.17
 9104.500   39.0    25.0      2.30     0.15
"""


def count_nulls_by_curve(las_text):
    las = lasio.read(io.StringIO(las_text))
    df = las.df()  # DEPT is the index; -999.25 is already NaN
    rows = []
    for col in df.columns:
        n_null = int(df[col].isna().sum())
        rows.append({"curve": col, "n_null": n_null, "null_pct": 100.0 * n_null / len(df)})
    return pd.DataFrame(rows).sort_values("null_pct", ascending=False).reset_index(drop=True)


def unreliable_curves(summary, threshold=20.0):
    return list(summary[summary["null_pct"] > threshold]["curve"])


summary = count_nulls_by_curve(LAS_TEXT)
print(summary.to_string(index=False))
print("Unreliable (>20% null):", unreliable_curves(summary))
