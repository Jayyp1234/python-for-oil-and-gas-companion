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
    """Read CSV, parse date columns to datetime, forward-fill gaps."""
    # TODO
    pass


def quality_report(csv_text):
    """Dict: n_records, date_columns, missing_before, missing_after."""
    # TODO
    pass


print(load_production(CSV_TEXT))
print(quality_report(CSV_TEXT))
