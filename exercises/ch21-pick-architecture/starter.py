
def monthly_cost(requests_per_day, managed_per_1k=0.20, instance_per_hr=0.25, ops_per_month=150.0):
    """Monthly cost of a managed endpoint (per call) vs a self-hosted box (always on)."""
    # TODO: reqs = requests_per_day * 30
    # TODO: managed = reqs / 1000 * managed_per_1k
    # TODO: self_hosted = instance_per_hr * 24 * 30 + ops_per_month
    # TODO: return {"managed": round(managed, 2), "self_hosted": round(self_hosted, 2)}
    return {"managed": 0.0, "self_hosted": 0.0}


def breakeven_requests_per_day(**kw):
    """Smallest daily volume at which the always-on box becomes the cheaper choice."""
    # TODO: binary-search the smallest requests_per_day where managed >= self_hosted
    return 0


breakeven = breakeven_requests_per_day()
print("break-even:", breakeven)
