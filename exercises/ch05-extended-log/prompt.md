Extend the chapter's triple-combo log to a **four-track display** by
adding **water saturation (Sw)** as a fourth track.

Use the following synthetic depth and curve data (provided in the
starter):

- `depth`: 7,000 to 7,500 ft, 250 points
- `gr`: gamma ray
- `rt`: deep resistivity (log scale)
- `phi`: density-derived porosity
- `sw`: water saturation in 0–1, low (~0.2) in the **hydrocarbon
  sand** between 7,200 and 7,350 ft, high (~0.8) elsewhere

Build a figure with **four side-by-side tracks** sharing the depth axis:

1. Track 1: gamma ray
2. Track 2: resistivity on a **log x-scale** (`set_xscale("log")`)
3. Track 3: porosity
4. Track 4: **water saturation Sw**, with the **area between Sw and
   1.0** filled in green (representing hydrocarbon-filled pore volume)
   using `ax.fill_betweenx(depth, sw, 1.0, ...)`.

All tracks must:

- Share the depth y-axis (`sharey=True`).
- Display **depth increasing downward** (invert the y-axis once).
- Have an x-axis label naming the curve, plus a track title.
