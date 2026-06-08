Raw production exports arrive as CSV with two recurring problems: date
columns come in as plain strings, and readings go missing. A standard
petroleum convention for short gaps is **forward-fill**: if today's reading
didn't come in, assume it equals yesterday's until a new value arrives.

The starter holds the export as `CSV_TEXT` (read it with
`pd.read_csv(io.StringIO(CSV_TEXT))`). Write two functions:

1. `load_production(csv_text)`: read the CSV, convert every column whose
   name contains `"date"` (case-insensitive) to a real datetime, then
   **forward-fill** missing values, and return the cleaned DataFrame.
2. `quality_report(csv_text)`: return a dict describing the load:
   `n_records` (row count), `date_columns` (list of detected date column
   names), `missing_before` (count of missing cells in the raw file), and
   `missing_after` (count remaining after the fill, should be 0).

A loader that quietly drops or mangles data is worse than one that fails;
the quality report is how you prove the load did what you think it did.
