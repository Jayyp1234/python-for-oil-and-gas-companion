def classify_wc_trend(monthly_wc):
    """Return 'Stable', 'Rising', or 'Rapid' based on the mean month-over-month change."""
    # TODO
    pass


print(classify_wc_trend([0.10, 0.11, 0.12, 0.13]))   # Stable
print(classify_wc_trend([0.10, 0.13, 0.16, 0.20]))   # Rising
print(classify_wc_trend([0.10, 0.20, 0.32, 0.50]))   # Rapid
