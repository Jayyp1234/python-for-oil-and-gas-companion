# ── Verified Chapter 19 drilling-benchmark spec + cost model (do not edit) ─
# Each well: (id, TD ft, formation hardness, drilling efficiency 0-1, non-productive-time fraction)
SPEC = [("A", 9000, 1.0, 0.92, 0.32), ("B", 11000, 1.6, 0.78, 0.44), ("C", 9500, 1.1, 0.95, 0.30),
        ("D", 12500, 1.9, 0.97, 0.28), ("E", 8800, 0.9, 0.70, 0.52), ("F", 10200, 1.4, 0.85, 0.38)]
DAYRATE = 280000.0   # $/day full rig spread
# ── end do-not-edit ──────────────────────────────────────────────────────


def benchmark(spec):
    """Cost-benchmark a list of wells two ways: raw cost-per-foot, and a
    DIFFICULTY-NORMALISED cost-per-foot that divides formation hardness out.

    Returns (rows, raw_worst, norm_worst):
      rows[wid] = {'cpf': float, 'cpf_norm': float, 'cost': float}
      raw_worst  = well with the highest RAW cpf  (penalises the hardest hole)
      norm_worst = well with the highest NORMALISED cpf (the true underperformer)
    """
    rows = {}
    for wid, td, hard, eff, npt in spec:
        rop = 110 / hard * eff                       # on-bottom ROP: rock AND practices
        days = (td / rop / 24) / (1 - npt)           # non-productive time inflates calendar days
        cost = days * DAYRATE
        rows[wid] = dict(cpf=cost / td, cpf_norm=(cost / td) / hard, cost=cost)   # divide difficulty OUT
    raw_worst = max(rows, key=lambda w: rows[w]["cpf"])
    norm_worst = max(rows, key=lambda w: rows[w]["cpf_norm"])
    return rows, raw_worst, norm_worst


rows, raw_worst, norm_worst = benchmark(SPEC)

for w in sorted(rows, key=lambda x: rows[x]["cpf_norm"]):
    print(f"  {w}: raw $/ft {rows[w]['cpf']:6.0f}   normalised $/ft {rows[w]['cpf_norm']:6.1f}")
print(f"raw cost/ft would flag well {raw_worst} (just the hardest hole)")
print(f"difficulty-normalised, the real underperformer is well {norm_worst}")
