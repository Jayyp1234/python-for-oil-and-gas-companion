# Open-Source Components & References

This book and companion are built entirely on open-source software and stand on a
body of published petroleum-engineering and data-science work. This page is the full
inventory: what the project depends on, what each piece does, and the references that
the methods come from.

## Software the book runs on

| Tool | License | Used for |
|---|---|---|
| [NumPy](https://numpy.org) | BSD-3 | Numerical arrays and linear algebra, the backbone of every calculation |
| [pandas](https://pandas.pydata.org) | BSD-3 | Tabular data: production records, well headers, fluid tables |
| [Matplotlib](https://matplotlib.org) | PSF/BSD-style | Plots: decline curves, log displays, crossplots, maps |
| [SciPy](https://scipy.org) | BSD-3 | Curve fitting, optimization, numerical integration |
| [scikit-learn](https://scikit-learn.org) | BSD-3 | The machine-learning models, metrics, and validation (Part IV) |
| [lasio](https://lasio.readthedocs.io) | MIT | Reading `.las` wireline-log files (Chapter 7) |
| [Pyodide](https://pyodide.org) | MPL-2.0 | Runs every exercise's Python in the browser / CI, no install required |
| [Quarto](https://quarto.org) | MIT | Renders the book (HTML + PDF) with executable code |
| [Jupyter](https://jupyter.org) | BSD-3 | Interactive notebooks |
| [js-yaml](https://github.com/nodeca/js-yaml) | MIT | Parsing exercise metadata in the build pipeline |

All of these are free to use and redistribute. The synthetic datasets and the
exercises in this repository are likewise free to use and adapt.

## References

The methods this book applies (but does not re-derive) come from these works:

**Petroleum & reservoir engineering**
- Ahmed, T. *Reservoir Engineering Handbook*, 5th ed. (2019).
- Dake, L. P. *Fundamentals of Reservoir Engineering* (1978).
- Economides, M. J., Hill, A. D., Ehlig-Economides, C., Zhu, D. *Petroleum Production Systems*, 2nd ed. (2013).

**Foundational methods**
- Arps, J. J. "Analysis of Decline Curves." *Trans. AIME* 160 (1945): 228–247.
- Archie, G. E. "The Electrical Resistivity Log as an Aid in Determining Some Reservoir Characteristics." *Trans. AIME* 146 (1942): 54–62.
- Asquith, G. B., Krygowski, D. *Basic Well Log Analysis*, 2nd ed. (2004).
- Society of Petroleum Engineers. *Petroleum Resources Management System (PRMS)* (2018).

**Python, data & machine learning**
- McKinney, W. *Python for Data Analysis* (2022).
- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (2022).
- Mohaghegh, S. D. *Shale Analytics: Data-Driven Analytics in Unconventional Resources* (2017).

**Scientific Python stack (papers)**
- Harris, C. R., et al. "Array Programming with NumPy." *Nature* 585 (2020): 357–362.
- Virtanen, P., et al. "SciPy 1.0." *Nature Methods* 17 (2020): 261–272.
- Pedregosa, F., et al. "Scikit-learn: Machine Learning in Python." *JMLR* 12 (2011): 2825–2830.
- Hunter, J. D. "Matplotlib: A 2D Graphics Environment." *CiSE* 9, no. 3 (2007): 90–95.

**Practitioner work**
- Okeke, J. "Machine Learning for Water Influx Prediction." SPE-228722-MS (2024).
- Okeke, J. "Nanotechnology Pipeline Coatings." SPE-228774-MS (2024).
