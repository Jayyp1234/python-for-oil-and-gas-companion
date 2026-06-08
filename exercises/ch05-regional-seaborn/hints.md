# Hints

## Hint 1

`fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))` gives three panels
in a row. Each Seaborn function takes `ax=axes[i]` to draw onto that
specific panel.

## Hint 2

Boxplot:
```python
sns.boxplot(data=well_data, x="Region", y="water_cut", ax=axes[0])
```
Seaborn handles the grouping automatically: one box per Region.

## Hint 3

Coloured scatter:
```python
sns.scatterplot(
    data=well_data, x="porosity", y="ip_rate", hue="Region", ax=axes[1]
)
```
The `hue=` argument colours each point by its Region and adds a
legend automatically.

## Hint 4

Grouped barplot: Seaborn computes the mean and adds an error bar:
```python
sns.barplot(data=well_data, x="Region", y="ip_rate", ax=axes[2])
```
No need to pre-aggregate.

## Hint 5

Don't forget per-panel titles (`ax.set_title(...)`) and the figure-level
title (`fig.suptitle(...)`). The grader checks for all of these.
