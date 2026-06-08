def classify_wc_trend(monthly_wc):
    diffs = [monthly_wc[i + 1] - monthly_wc[i] for i in range(len(monthly_wc) - 1)]
    mean_change = sum(diffs) / len(diffs)

    if abs(mean_change) < 0.02:
        return "Stable"
    if mean_change > 0.05:
        return "Rapid"
    return "Rising"


for series in [[0.10, 0.11, 0.12, 0.13],
               [0.10, 0.13, 0.16, 0.20],
               [0.10, 0.20, 0.32, 0.50]]:
    print(series, "→", classify_wc_trend(series))
