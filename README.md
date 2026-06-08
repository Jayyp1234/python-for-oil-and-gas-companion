# Python for Oil & Gas: Companion

The open companion to the book *Python for Oil & Gas*: the datasets every example
runs on, all 168 graded exercises, and the workflow that validates them. Clone it,
run the code, and work the exercises on your own machine.

> **Links** &nbsp;·&nbsp; 📖 Book: `<!-- TODO: add book URL -->` &nbsp;·&nbsp; 🌐 Website: `<!-- TODO: add website URL -->`
>
> _(Maintainer note: drop the public URLs above once they are live; the same links go into the book's closing chapter and the website footer.)_

## What's inside

```
.
├── datasets/        # synthetic-but-physical generators + the real production CSV
│   ├── generators.py
│   ├── production.csv
│   └── README.md            # data dictionary + provenance
├── exercises/       # the 168 graded exercises (one folder each)
│   └── ch01-…/ … ch22-…/    # meta.yaml, prompt.md, starter.py, solution.py,
│                            # visible_tests.py, hidden_tests.py, hints.md
├── tools/           # the validation/build pipeline (runs each exercise in Pyodide)
│   ├── build-course.mjs
│   ├── course_assert.py
│   └── package.json
├── .github/workflows/ci.yml # CI: validate every exercise + smoke-test the datasets
├── requirements.txt
└── OPEN_SOURCE.md   # every open-source component used, and the book's references
```

## Quickstart

**1. Use the datasets.**

```bash
pip install -r requirements.txt
```

```python
from datasets import generators as G

field = G.make_field(seed=11)        # a daily multi-well surveillance feed
print(G.well_kpis(field))            # the surveillance scorecard

well = G.make_well("OD-001", seed=1) # logs + facies + Archie Sw for one well
print(G.stoiip_of(1200, 34, 0.24, 0.30, 1.25), "MMSTB")   # volumetric oil in place
```

See [`datasets/README.md`](datasets/README.md) for the full data dictionary.

**2. Work an exercise.** Each folder under `exercises/` is self-contained:
`prompt.md` states the task, `starter.py` is your scaffold, `solution.py` is a
reference answer, and the tests are what the grader runs. Edit the starter until the
tests pass.

**3. Validate exercises** (the same check CI runs; each runs in a sandboxed Pyodide
runtime, so it needs no local Python):

```bash
cd tools
npm install
node build-course.mjs --only ch19-tune-the-qc-net   # one exercise
node build-course.mjs                                # all 168 + write course-bundle.json
```

## How the exercises are graded

Every exercise ships **visible** tests (shown to the learner, with the headline
numbers) and **hidden** tests (an anti-hardcode lock: they recompute the answer
independently on fresh inputs, so a constant or arg-ignoring "solution" fails). The
validator confirms each `solution.py` passes both and each `starter.py` fails, so
the whole set stays honest.

## Workflows

- **`tools/build-course.mjs`** is the course-build pipeline: it loads each exercise,
  runs its solution and tests in Pyodide, and (without `--only`) writes a single
  `course-bundle.json`.
- **`.github/workflows/ci.yml`** runs the GitHub Actions that validate every exercise
  on push and smoke-test the dataset generators.
- **`datasets/generators.py`** is the data layer the whole book and course sit on.

## Credits

Built entirely on open-source software and published petroleum-engineering work; see
[`OPEN_SOURCE.md`](OPEN_SOURCE.md) for the full inventory and references. The datasets
and exercises here are free to use and adapt.
