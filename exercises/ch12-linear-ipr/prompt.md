## Exercise 12.1: Linear IPR

A well has a productivity index of 12 STB/day/psi and a reservoir pressure of 3,800 psi. Calculate and plot the IPR curve. Determine the flow rate at Pwf = 2,000 psi, 1,000 psi, and 0 psi.

---

This is the **supply side** of nodal analysis: the inflow performance
relationship (IPR). For an undersaturated reservoir, where the flowing
bottomhole pressure stays above the bubble point, the rate the reservoir
delivers is a straight line in pressure:

$$q_o = J \times (P_e - P_{wf})$$

That single relation, verbatim from the chapter, is all you need here.

**Your task:** write a function and run the driver:

1. Write `linear_ipr(Pe, J, Pwf_array)` that returns a numpy array of oil
   rates `qo = J * (Pe - Pwf_array)`, the straight-line IPR. Accept
   `Pwf_array` as anything array-like (a numpy array or a plain list) and
   return a numpy array of the same length.

2. Using the embedded constants `J = 12.0` (STB/day/psi) and `PE = 3800.0`
   (psi), build `PWF_TEST = np.array([2000.0, 1000.0, 0.0])` and assign
   `q_test = linear_ipr(PE, J, PWF_TEST)`.

3. Pull out the three exact scalars the tests read:
   - `q_at_2000 = float(q_test[0])`, rate at Pwf = 2000 psi
   - `q_at_1000 = float(q_test[1])`, rate at Pwf = 1000 psi
   - `q_at_zero = float(q_test[2])`, rate at Pwf = 0 psi
   - `aof = float(q_at_zero)`, the absolute open flow (rate when Pwf = 0)

The names the grader reads are: `linear_ipr`, `q_test`, `q_at_2000`,
`q_at_1000`, `q_at_zero`, and `aof`.

> **Think about it:** the straight line has a constant slope equal to `J`,
> every psi of extra drawdown buys you exactly `J` more STB/day. The absolute
> open flow `aof = J * PE` is the rate if you could pull Pwf all the way to
> zero. But notice the chapter's bubble point sits at `Pb = 3200` psi: at
> `Pwf = 2000`, `1000`, and `0` you are *well below* `Pb`, so in reality the
> curve would bend (gas comes out of solution and chokes the oil). The linear
> model is only strictly valid **above the bubble point**; here we compute it
> anyway as the reference straight line. Why does a stronger drawdown always
> add the same `J` barrels per psi, no matter where you are on the line?
