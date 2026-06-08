# ── (a) Independent from-scratch NPV recompute on FRESH inputs ───────────
# Different price, discount rate, and horizon than any visible test, computed
# with an explicit loop that NEVER calls lift_npv. A hardcoded constant cannot
# match this.
_capex, _opcost, _rate0 = ESP['capex'], ESP['opcost'], ESP['rate0']
_price, _disc, _years, _decline = 60.0, 0.12, 3, 0.15
_ref = -_capex
for _y in range(1, _years + 1):
    _rate = _rate0 * (1 - _decline) ** (_y - 1)
    _ref += _rate * 365.0 * (_price - _opcost) / (1 + _disc) ** _y
expect(lift_npv(_capex, _opcost, _rate0, _price, _decline, _years, _disc),
       _ref, tol={"rel": 1e-6},
       name="lift_npv matches an independent loop on fresh inputs (price=60, disc=0.12, years=3)",
       hint="The DCF must reproduce a hand-rolled sum, not a memorized number.")

# ── (b) Defeat a hardcoded 'ESP': a SWAPPED scenario where gas lift wins ──
# Give gas lift a crushing rate advantage (5000 vs 500 STB/d). A correct
# compare_lift must now report 'GAS_LIFT'.
_esp_weak = {'capex': 350000.0, 'opcost': 5.0, 'rate0': 500.0}
_gl_strong = {'capex': 150000.0, 'opcost': 8.0, 'rate0': 5000.0}
_ne, _ng, _bw = compare_lift(_esp_weak, _gl_strong, OIL_PRICE,
                             ANNUAL_DECLINE, YEARS, DISCOUNT_RATE)
expect_true(_bw == 'GAS_LIFT',
            name="swapped scenario: gas lift wins -> better == 'GAS_LIFT'",
            hint="A 'return ESP' stub fails here.")
expect_true(_ng > _ne,
            name="swapped scenario: gas-lift NPV exceeds ESP NPV")

# Independently recompute both swapped NPVs (no call to lift_npv/compare_lift).
def _dcf(capex, opcost, rate0, price, decline, years, disc):
    total = -capex
    for y in range(1, years + 1):
        r = rate0 * (1 - decline) ** (y - 1)
        total += r * 365.0 * (price - opcost) / (1 + disc) ** y
    return total

_ne_ref = _dcf(350000.0, 5.0, 500.0, OIL_PRICE, ANNUAL_DECLINE, YEARS, DISCOUNT_RATE)
_ng_ref = _dcf(150000.0, 8.0, 5000.0, OIL_PRICE, ANNUAL_DECLINE, YEARS, DISCOUNT_RATE)
expect(_ne, _ne_ref, tol={"rel": 1e-6},
       name="swapped ESP NPV matches the independent DCF")
expect(_ng, _ng_ref, tol={"rel": 1e-6},
       name="swapped gas-lift NPV matches the independent DCF")

# ── (c) Physical relationships of a DCF model ────────────────────────────
# 1) NPV is monotone increasing in oil price (higher price -> more margin).
expect_true(
    lift_npv(350000.0, 5.0, 2200.0, 75.0, 0.15, 5, 0.10) >
    lift_npv(350000.0, 5.0, 2200.0, 50.0, 0.15, 5, 0.10),
    name="NPV increases with oil price (75 > 50)")

# 2) NPV decreases as the discount rate rises (later cash worth less).
expect_true(
    lift_npv(350000.0, 5.0, 2200.0, 75.0, 0.15, 5, 0.20) <
    lift_npv(350000.0, 5.0, 2200.0, 75.0, 0.15, 5, 0.05),
    name="NPV decreases as discount rate rises (0.20 < 0.05)")

# 3) Closed form: with zero decline AND zero discount, the NPV reduces to
#    -capex + years * rate0 * 365 * (price - opcost). Assert the loop matches
#    that algebraic identity exactly (to floating tolerance).
_closed = -350000.0 + YEARS * 2200.0 * 365.0 * (OIL_PRICE - 5.0)
expect(lift_npv(350000.0, 5.0, 2200.0, OIL_PRICE, 0.0, YEARS, 0.0),
       _closed, tol={"rel": 1e-9},
       name="zero-decline, zero-discount NPV equals the closed form",
       hint="No decline and no discounting -> a flat annuity minus capex.")

# 4) Base-case sanity: compare_lift's NPVs equal a direct independent DCF.
_be, _bg, _bb = compare_lift(ESP, GAS_LIFT, OIL_PRICE, ANNUAL_DECLINE, YEARS, DISCOUNT_RATE)
expect(_be, _dcf(350000.0, 5.0, 2200.0, OIL_PRICE, ANNUAL_DECLINE, YEARS, DISCOUNT_RATE),
       tol={"rel": 1e-6}, name="base-case ESP NPV matches independent DCF")
expect(_bg, _dcf(150000.0, 8.0, 1800.0, OIL_PRICE, ANNUAL_DECLINE, YEARS, DISCOUNT_RATE),
       tol={"rel": 1e-6}, name="base-case gas-lift NPV matches independent DCF")
expect_true(_bb == 'ESP', name="base-case decision is ESP")
