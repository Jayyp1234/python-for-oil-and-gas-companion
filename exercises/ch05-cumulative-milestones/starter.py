import numpy as np
import matplotlib.pyplot as plt

months = np.arange(0, 36)
rate = 1500 * np.exp(-0.04 * months)

cum_stb = None         # np.cumsum(rate * 30)
month_100k = None      # first month where cum_stb >= 100_000
month_250k = None      # first month where cum_stb >= 250_000

# TODO: plot cumulative in kSTB, axvline at each milestone month, with text label
# fig, ax = plt.subplots(figsize=(10, 5))
# ax.plot(months, cum_stb / 1000, ...)
# ax.axvline(month_100k, ...); ax.text(...)
# ax.axvline(month_250k, ...); ax.text(...)
# plt.show()
