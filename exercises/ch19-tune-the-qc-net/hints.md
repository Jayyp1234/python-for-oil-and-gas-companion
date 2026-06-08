# Hints

## Hint 1

Build the broken well and the feature matrix exactly as the chapter's QC step
does: four logs, with resistivity on its log scale:
```python
new = broken_well(seed=seed)
Xq = StandardScaler().fit_transform(
    np.column_stack([new.GR, new.RHOB, new.NPHI, np.log10(new.RT)]))
bad_rows = set(sum(FAULTS.values(), []))   # every row that belongs to an injected fault
```
`FAULTS` is a dict `{name: [rows]}`; a fault is *caught* if **any** of its rows
is flagged.

## Hint 2

For each contamination, fit a fresh isolation forest and read off the three
counts. `predict(Xq) == -1` is the flagged mask:
```python
flag = IsolationForest(contamination=c, random_state=0).fit(Xq).predict(Xq) == -1
faults_caught = sum(any(flag[r] for r in rows) for rows in FAULTS.values())
false_alarms  = int(sum(flag[i] and i not in bad_rows for i in range(len(new))))
sweep[round(float(c), 3)] = dict(faults_caught=int(faults_caught),
                                 false_alarms=false_alarms, n_flag=int(flag.sum()))
```
Round the key so `0.10` and `0.1` do not split into two entries.

## Hint 3

The lowest setting that already clears every fault is the operating point:
```python
hits = [c for c, v in sweep.items() if v['faults_caught'] == 4]
lowest_c = float(min(hits)) if hits else None
```
On the default data this is `0.02`, and it flags **0** false alarms, while
`0.15` flags **52** for no extra catch. That is the whole lesson: on a long
logging run, "catch everything" is bought with a flood of false alarms a human
then has to clear by hand, so you pick the *lowest* contamination that clears the
known faults, not the highest you can stomach.
