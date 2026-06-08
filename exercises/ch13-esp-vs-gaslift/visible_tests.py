# The two functions exist and the module-scope answers are produced.
expect_true(callable(lift_npv), name="lift_npv is a function")
expect_true(callable(compare_lift), name="compare_lift is a function")

# ── NPV magnitude anchors (real numbers from the reference solution) ─────
# ESP: capex 350k, opcost $5/STB, rate0 2200 STB/d; gas lift: 150k, $8, 1800.
# Five years of 365-day cash flows at $75/bbl with 15% decline, discounted 10%.
expect(npv_esp, 162545210.7950276, tol={"rel": 1e-4},
       name="ESP NPV ~ $162.5M at base case",
       hint="NPV = -capex + sum over y of annual_oil*(price-opcost)/(1+disc)**y.")
expect(npv_gl, 127415989.75246969, tol={"rel": 1e-4},
       name="Gas-lift NPV ~ $127.4M at base case",
       hint="Same DCF, but rate0=1800, opcost=8, capex=150000.")

# ── The decision: ESP wins (higher rate AND lower per-barrel cost) ──────
expect_true(better == 'ESP',
            name="ESP is the more profitable option (string equality)",
            hint="better is the option with the higher NPV.")
expect_true(npv_esp > npv_gl,
            name="ESP NPV exceeds gas-lift NPV at the base case")

# ── A single-year, zero-capex run has positive operating cash flow ──────
# price ($75) > opcost ($5), so the operating margin is positive even before
# any capital is spent.
expect_true(lift_npv(0, 5, 2200, 75, 0.15, 1, 0.10) > 0,
            name="one-year zero-capex NPV is positive (operating margin > 0)",
            hint="With capex=0 the NPV is just the discounted first-year margin.")
