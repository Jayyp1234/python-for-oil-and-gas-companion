import numpy as np

# Cumulative computed correctly
expected_cum = np.cumsum(1500 * np.exp(-0.04 * np.arange(0, 36)) * 30)
expect_true(np.allclose(np.asarray(cum_stb), expected_cum, rtol=1e-9),
            name="cum_stb = cumsum(rate * 30)",
            hint="cum_stb = np.cumsum(rate * 30) - bopd × days = STB.")

# Milestone months are the indices of first crossings
expected_100k = int(np.argmax(expected_cum >= 100_000))
expected_250k = int(np.argmax(expected_cum >= 250_000))
expect(month_100k, expected_100k, name="month_100k = first month cum >= 100k STB")
expect(month_250k, expected_250k, name="month_250k = first month cum >= 250k STB")
expect_true(month_100k < month_250k,
            name="100k milestone reached before 250k")
