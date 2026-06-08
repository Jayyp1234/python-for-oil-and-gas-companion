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
      raw_worst  = well with the highest RAW cpf
      norm_worst = well with the highest NORMALISED cpf (the true underperformer)
    """
    rows = {}
    # TODO: for wid, td, hard, eff, npt in spec:
    # TODO:     rop = 110 / hard * eff
    # TODO:     days = (td / rop / 24) / (1 - npt)
    # TODO:     cost = days * DAYRATE
    # TODO:     rows[wid] = dict(cpf=cost / td, cpf_norm=(cost / td) / hard, cost=cost)
    # TODO: raw_worst = max(rows, key=lambda w: rows[w]["cpf"])
    # TODO: norm_worst = max(rows, key=lambda w: rows[w]["cpf_norm"])
    # TODO: return rows, raw_worst, norm_worst
    return {}, None, None


# TODO: rows, raw_worst, norm_worst = benchmark(SPEC)
rows, raw_worst, norm_worst = {}, None, None

print("raw worst:", raw_worst, " normalised worst:", norm_worst)
