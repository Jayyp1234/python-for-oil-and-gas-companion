def starts(actual, prefix, name):
    expect_true(
        isinstance(actual, str) and actual.startswith(prefix),
        name=name,
        hint=f"Expected the alert to start with {prefix!r}; got {actual!r}.",
    )

# Watered Out outranks Rapid Decline.
starts(production_alert("A", 400, 1000, 0.95),  "Critical: Watered Out",       "watered-out beats rapid decline")
# 40% rate drop with safe water cut → Rapid Decline.
starts(production_alert("A", 600, 1000, 0.10),  "Critical: Rapid Decline",     "40% drop → Rapid Decline")
# 80% water cut, no decline → High Water Cut.
starts(production_alert("A", 1000, 1000, 0.80), "Warning: High Water Cut",     "80% water cut → High Water Cut")
# 20% rate drop → Significant Decline.
starts(production_alert("A",  800, 1000, 0.10), "Warning: Significant Decline", "20% drop → Significant Decline")
# 25% rise → Info: Rate Increase.
starts(production_alert("A", 1250, 1000, 0.10), "Info: Rate Increase",          "25% rise → Info: Rate Increase")
# Quiet conditions → Normal.
starts(production_alert("A", 1000, 1000, 0.10), "Normal",                       "stable conditions → Normal")
