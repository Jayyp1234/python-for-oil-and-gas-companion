## Exercise 13.3: Water Disposal Cost
A field produces 4,000 bbl/day of water that must be disposed at $2.50/bbl. Write a function that calculates net revenue (oil revenue minus water disposal cost minus operating cost) and optimize the allocation to maximize net revenue instead of gross oil.

---

The chapter's linear program maximised **barrels of oil**. But a barrel of oil
is not pure profit: every STB carries an operating cost, and on high-water-cut
wells you also pay to truck away the produced water. On OML 58 the disposal
contract runs **$2.50/bbl** of water, and at 45% water cut that surcharge can
quietly eat a well's margin. So we re-solve the same 5-well allocation, but now
the objective is **net revenue ($/day)**, not oil rate.

The verified 5-well dataset, the facility limits, and the three constraint
coefficients are embedded for you exactly as they appear in the chapter. **Do
not re-derive the physics or the constraint matrix.** The constants are:

```
MAX_OIL = [1200, 800, 600, 1500, 900]   STB/d   (per-well max oil rate)
GOR     = [450, 1200, 300, 800, 600]     scf/STB
WC      = [0.15, 0.05, 0.45, 0.10, 0.30] water-cut fraction
OP_COST = [12, 18, 8, 15, 10]            $/STB oil
MAX_LIQUID = 3000  bbl/d,  MAX_GAS = 2.0 MMscf/d,  MAX_WATER = 300 bbl/d
OIL_PRICE = 75.0 $/bbl,    WATER_DISPOSAL = 2.50 $/bbl water
```

Your tasks:

1. Write `net_revenue_per_stb(price, op_cost, wc, disposal)`:
   - Return an array of per-well net revenue **per STB of oil**:
     `price - op_cost_i - disposal * (wc_i / (1 - wc_i))`.
   - The `wc/(1 - wc)` term is the **barrels of water produced per STB of oil**,
     so `disposal * wc/(1 - wc)` is the disposal cost charged to each oil barrel.

2. Write
   `optimize_net_revenue(max_oil, gor, wc, op_cost, price, disposal, max_liquid, max_gas, max_water)`:
   - Maximise `sum(net_per_i * rate_i)` where `net_per` comes from task 1.
   - Use the chapter's three facility constraints, with
     `A_ub = np.array([1/(1 - wc), gor/1e6, wc/(1 - wc)])` and
     `b_ub = [max_liquid, max_gas, max_water]`, and bounds `0 <= rate_i <= max_oil_i`.
   - Because `linprog` minimises, pass `c = -net_revenue_per_stb(...)`.
   - Return `(rates, total_net_revenue, total_oil)` in that order, where
     `total_net_revenue` is the optimised net revenue in $/day (a positive number)
     and `total_oil = sum(rates)`.

3. Build the two output values the tests read:
   ```python
   net_per = net_revenue_per_stb(OIL_PRICE, OP_COST, WC, WATER_DISPOSAL)
   rates_net, total_net, total_oil = optimize_net_revenue(
       MAX_OIL, GOR, WC, OP_COST, OIL_PRICE, WATER_DISPOSAL,
       MAX_LIQUID, MAX_GAS, MAX_WATER)
   ```

> **Think about it:** well A-03 carries the field's worst water cut (45%) yet has
> the *highest* net revenue per STB, because its $8/STB operating cost is the
> cheapest. Net economics, not water cut alone, decides who gets choked. As the
> disposal tariff climbs, watch the *mean* pressure-style invariant of this
> problem: the optimal rates barely move (water still binds at 300 bbl/d), so
> the dollar value falls but the barrels stay put. Why would raising the disposal
> cost lower total net revenue without changing which wells flow?
