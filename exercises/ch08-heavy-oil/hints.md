# Hints

## Hint 1

`dead_visc_by_api` just walks `api_list` and calls the correlation once per
API. A dict comprehension is the clean way:
`{api: beggs_robinson_dead_oil(T_F, api) for api in api_list}`. Note the
argument order: `beggs_robinson_dead_oil(T_F, API)` takes temperature first.

## Hint 2

For `first_api_below`, you want the *lowest* API that still passes, and the
input list may not be sorted. Iterate over `sorted(api_list)` and return the
first one whose `mu_od` is strictly below `threshold_cp`. If the loop finishes
without finding one, fall through to `return None`.

## Hint 3

At `T_F = 150`, the 10 API tar is about 97 cp and the 15 API crude is about
37 cp. So with the 50 cp cold-flow limit, `pumpable_api` should come out to
`15`. Set `visc_by_api = dead_visc_by_api(API_LIST, T_F)` and
`pumpable_api = first_api_below(COLD_FLOW_LIMIT_CP, API_LIST, T_F)`. If you add
the optional plot, a log y-axis (`plt.yscale("log")`) makes the steep collapse
in viscosity readable.
