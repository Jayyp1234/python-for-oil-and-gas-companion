def production_alert(well_name, current_rate, previous_rate, water_cut):
    change = (current_rate - previous_rate) / previous_rate

    if water_cut > 0.90:
        return f"Critical: Watered Out ({well_name})"
    if change < -0.30:
        return f"Critical: Rapid Decline ({well_name})"
    if water_cut > 0.75:
        return f"Warning: High Water Cut ({well_name})"
    if change < -0.15:
        return f"Warning: Significant Decline ({well_name})"
    if change > 0.20:
        return f"Info: Rate Increase ({well_name})"
    return f"Normal ({well_name})"


for w, cur, prev, wc in [
    ("OD-001",  900, 1000, 0.95),
    ("OD-002",  600, 1000, 0.50),
    ("OD-003", 1000, 1000, 0.80),
    ("OD-004", 1250, 1000, 0.10),
    ("OD-005", 1000, 1000, 0.10),
]:
    print(production_alert(w, cur, prev, wc))
