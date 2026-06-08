# ── Verified OML economic constants (do not edit) ────────────────────────
# Book Exercise 13.9 values; discount rate is the standard 10% hurdle rate
# (the book omits it, so it is an explicit parameter here).
OIL_PRICE = 75.0          # oil price, $/bbl
ANNUAL_DECLINE = 0.15     # production decline, fraction per year
YEARS = 5                 # evaluation horizon
DISCOUNT_RATE = 0.10      # hurdle rate (book omits; standard 10%)
DAYS_PER_YEAR = 365.0     # producing days per year

ESP = {'capex': 350000.0, 'opcost': 5.0, 'rate0': 2200.0}      # electric submersible pump
GAS_LIFT = {'capex': 150000.0, 'opcost': 8.0, 'rate0': 1800.0}  # gas lift


def lift_npv(capex, opcost, rate0, price, decline, years, disc, days_per_year=365.0):
    """Discounted-cash-flow NPV of an artificial-lift option.

    For year y in 1..years:
      rate       = rate0 * (1 - decline) ** (y - 1)   # start-of-year rate, STB/d
      annual_oil = rate * days_per_year               # STB that year
      cash_flow  = annual_oil * (price - opcost)      # net $ that year
      discounted = cash_flow / (1 + disc) ** y
    NPV = -capex + sum(discounted). Return a float.
    """
    # TODO: npv = -capex
    # TODO: for y in range(1, years + 1):
    # TODO:     rate = rate0 * (1 - decline) ** (y - 1)
    # TODO:     annual_oil = rate * days_per_year
    # TODO:     cash_flow = annual_oil * (price - opcost)
    # TODO:     npv += cash_flow / (1 + disc) ** y
    # TODO: return float(npv)
    pass


def compare_lift(esp, gas_lift, price, decline, years, disc):
    """Return (npv_esp, npv_gl, better) where better is 'ESP' or 'GAS_LIFT'.

    Each option dict supplies its own capex, opcost, and rate0.
    `better` is whichever option has the higher NPV.
    """
    # TODO: npv_esp = lift_npv(esp['capex'], esp['opcost'], esp['rate0'],
    # TODO:                    price, decline, years, disc)
    # TODO: npv_gl = lift_npv(gas_lift['capex'], gas_lift['opcost'], gas_lift['rate0'],
    # TODO:                   price, decline, years, disc)
    # TODO: better = 'ESP' if npv_esp > npv_gl else 'GAS_LIFT'
    # TODO: return npv_esp, npv_gl, better
    pass


# TODO: npv_esp, npv_gl, better = compare_lift(ESP, GAS_LIFT, OIL_PRICE,
# TODO:                                         ANNUAL_DECLINE, YEARS, DISCOUNT_RATE)
npv_esp = None
npv_gl = None
better = None

print("NPV ESP      ($):", npv_esp)
print("NPV Gas Lift ($):", npv_gl)
print("Better option   :", better)
