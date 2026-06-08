
def monthly_cost(requests_per_day, managed_per_1k=0.20, instance_per_hr=0.25, ops_per_month=150.0):
    """Monthly cost of a managed endpoint (per call) vs a self-hosted box (always on)."""
    reqs = requests_per_day * 30
    managed = reqs / 1000 * managed_per_1k
    self_hosted = instance_per_hr * 24 * 30 + ops_per_month
    return {"managed": round(managed, 2), "self_hosted": round(self_hosted, 2)}


def breakeven_requests_per_day(**kw):
    """Smallest daily volume at which the always-on box becomes the cheaper choice."""
    lo, hi = 1, 100_000_000
    while lo < hi:
        mid = (lo + hi) // 2
        c = monthly_cost(mid, **kw)
        lo, hi = (mid + 1, hi) if c["managed"] < c["self_hosted"] else (lo, mid)
    return lo


breakeven = breakeven_requests_per_day()
print("at 2,000/day  :", monthly_cost(2_000))
print("at 20,000/day :", monthly_cost(20_000))
print("at 200,000/day:", monthly_cost(200_000))
print("break-even    :", breakeven, "requests/day")
