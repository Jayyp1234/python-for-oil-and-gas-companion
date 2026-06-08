Take the synthetic well data provided in the starter (40 wells, each with
porosity, IP rate, and water cut), assign each well to a `"North"` or
`"South"` region, then build a **3-panel comparison** using **Seaborn**.

The starter provides a `well_data` pandas DataFrame and adds a `Region`
column. Your job is to build a 1×3 figure with:

1. **`axes[0]`**: `sns.boxplot` of `water_cut` grouped by `Region`.
2. **`axes[1]`**: `sns.scatterplot` of `ip_rate` vs `porosity`,
   coloured by `Region` (`hue="Region"`).
3. **`axes[2]`**: `sns.barplot` of mean `ip_rate` by `Region`.
   Seaborn's barplot computes the mean automatically and shows a
   confidence interval as the error bar.

Each panel needs a title; the figure needs a `fig.suptitle`.

> **Think about it:** if the boxplots show meaningfully different water
> cut distributions between North and South, what geological
> explanations might account for that? How would you design a follow-up
> analysis to test those hypotheses?
