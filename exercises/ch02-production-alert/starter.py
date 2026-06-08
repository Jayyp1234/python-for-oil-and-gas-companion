def production_alert(well_name, current_rate, previous_rate, water_cut):
    """
    Return one of the six alert strings (priority order matters).
    """
    # TODO
    pass


print(production_alert("OD-001",  900, 1000, 0.95))   # Watered Out
print(production_alert("OD-002",  600, 1000, 0.50))   # Rapid Decline
print(production_alert("OD-003",  900, 1000, 0.10))   # Normal
