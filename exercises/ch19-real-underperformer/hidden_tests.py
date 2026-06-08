# ── A FRESH spec whose worst wells are NOT B/E -- defeats a hardcoded answer ──
# Here a deep, hard, badly-drilled well (U) is the raw-worst, while a shallow,
# soft, inefficient well (R) is the true (normalised) underperformer. A function
# that returns "B"/"E" or ignores `spec` cannot pass.
_DIV = [("U", 16000, 2.6, 0.74, 0.42), ("Q", 9200, 1.2, 0.95, 0.25),
        ("R", 8000, 0.80, 0.66, 0.50), ("T", 9800, 1.3, 0.85, 0.36)]


def _recompute(spec):
    out = {}
    for wid, td, hard, eff, npt in spec:
        rop = 110 / hard * eff
        days = (td / rop / 24) / (1 - npt)
        cost = days * DAYRATE
        out[wid] = dict(cpf=cost / td, cpf_norm=(cost / td) / hard, cost=cost)
    return out


_drows, _draw, _dnorm = benchmark(_DIV)
_ind = _recompute(_DIV)

# (a) every reported cost matches an independent from-scratch recompute ──
for _w in _ind:
    expect(_drows[_w]["cpf"], _ind[_w]["cpf"], tol={"abs": 1e-6},
           name=f"fresh spec: well {_w} raw cpf matches an independent recompute")
    expect(_drows[_w]["cpf_norm"], _ind[_w]["cpf_norm"], tol={"abs": 1e-6},
           name=f"fresh spec: well {_w} normalised cpf matches an independent recompute")

# (b) the rankings on the fresh spec are the true argmaxes (not B/E) ─────
expect_true(_draw == max(_ind, key=lambda w: _ind[w]["cpf"]) == "U",
            name="fresh spec: raw_worst is the deep, hard hole U",
            hint="raw_worst must come from the spec passed in, not a constant.")
expect_true(_dnorm == max(_ind, key=lambda w: _ind[w]["cpf_norm"]) == "R",
            name="fresh spec: the true underperformer is the shallow, inefficient well R")
expect_true(_draw != _dnorm,
            name="fresh spec: raw and normalised rankings still disagree -- the lesson holds")

# (c) hardening the spec's easiest well does not rescue a badly-drilled one ──
# Make R's rock as hard as U's; R is still the normalised underperformer.
_hard_R = [(w, td, (2.6 if w == "R" else hard), eff, npt) for (w, td, hard, eff, npt) in _DIV]
_, _, _hn = benchmark(_hard_R)
expect_true(_hn == max(_recompute(_hard_R), key=lambda w: _recompute(_hard_R)[w]["cpf_norm"]),
            name="hardening R's rock: norm_worst still tracks the worst-drilled well")

# (d) same-spec sanity: reported rows equal an independent recompute on SPEC ──
_base = _recompute(SPEC)
expect(rows["E"]["cpf_norm"], _base["E"]["cpf_norm"], tol={"abs": 1e-6},
       name="reported E normalised cpf equals a from-scratch recompute on SPEC")
expect(rows["B"]["cpf"], _base["B"]["cpf"], tol={"abs": 1e-6},
       name="reported B raw cpf equals a from-scratch recompute on SPEC")
