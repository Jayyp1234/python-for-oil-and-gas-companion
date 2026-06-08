import io
import pandas as pd

CSV_TEXT = """date,oil_bopd,water_bwpd,fwhp_psi
2024-01-01,1500,100,2200
2024-02-01,,110,2180
2024-03-01,1440,,2150
2024-04-01,1410,140,
2024-05-01,1380,150,2090
"""


def load_production(csv_text):
    df = pd.read_csv(io.StringIO(csv_text))
    for col in df.columns:
        if "date" in col.lower():
            df[col] = pd.to_datetime(df[col])
    return df.ffill()


def quality_report(csv_text):
    raw = pd.read_csv(io.StringIO(csv_text))
    clean = load_production(csv_text)
    return {
        "n_records": len(raw),
        "date_columns": [c for c in raw.columns if "date" in c.lower()],
        "missing_before": int(raw.isna().sum().sum()),
        "missing_after": int(clean.isna().sum().sum()),
    }


clean = load_production(CSV_TEXT)
print(clean)
report = quality_report(CSV_TEXT)
print(f"Loaded {report['n_records']} records, "
      f"filled {report['missing_before']} gaps, "
      f"{report['missing_after']} missing remain.")
