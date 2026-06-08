# Hints

## Hint 1

`corey_relperm` returns `(kro, krw)` for whatever `Sw` array you pass it. You
do not derive anything; just call it on the shared `SW` grid, once per `nw`,
keeping the oil exponent fixed at `no=NO` and only changing `nw`. The normalized
saturation `Sn = (Sw - SWI) / (1 - SWI - SOR)` runs from 0 at `SWI` to 1 at
`1 - SOR`, which is why every `krw` curve starts at 0 and ends at `KRW_MAX`.

## Hint 2

`kr_curves` is a one-line dict comprehension; store the tuple, do not split it:

```python
def kr_curves(nw_list):
    return {
        nw: corey_relperm(SW, SWI, SOR, kro_max=KRO_MAX, krw_max=KRW_MAX,
                          no=NO, nw=nw)
        for nw in nw_list
    }

curves_by_nw = kr_curves(NW_LIST)
```

Each value is `(kro, krw)`, so `curves_by_nw[3][1]` is the `nw=3` water curve.
Since `krw = krw_max * Sn**nw` and `Sn < 1` in the interior, a *bigger* `nw`
pushes `krw` *down*; that is the sensitivity you are showing.

## Hint 3

Plot both curves for every `nw` on one axes (at least `2 * len(nw_list)` lines):

```python
def plot_kr_families(nw_list):
    fig, ax = plt.subplots(figsize=(7, 5))
    curves = kr_curves(nw_list)
    for nw in nw_list:
        kro, krw = curves[nw]
        ax.plot(SW, kro, "--")
        ax.plot(SW, krw, label=f"krw (nw={nw})")
    ax.set_xlabel("Water saturation Sw (v/v)")
    ax.set_ylabel("Relative permeability kr")
    ax.set_title("OML 58 Corey curves: water-exponent sensitivity")
    ax.legend()
    return fig
```

Return the `Figure`, not the axes. The grader reads `ax.lines`, the labels, and
the title. Styling beyond that is yours to choose.
