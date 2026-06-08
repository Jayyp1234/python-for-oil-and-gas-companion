import matplotlib.pyplot as plt

formation_tops = {
    "OD-001": {"Benin": 200, "Agbada": 3800, "Akata": 8200, "E3000": 9400},
    "OD-003": {"Benin": 180, "Agbada": 3650, "Akata": 8050, "E3000": 9150},
    "OD-005": {"Benin": 220, "Agbada": 3900, "Akata": 8400, "E3000": 9600},
    "OD-007": {"Benin": 160, "Agbada": 3600, "Akata": 7950},
}


def wells_with_formation(db, formation):
    return [well for well, tops in db.items() if formation in tops]


def average_top_depth(db, formation):
    depths = [tops[formation] for tops in db.values() if formation in tops]
    return sum(depths) / len(depths) if depths else None


def formation_at_depth(db, well, depth_ft):
    candidates = [(fm, top) for fm, top in db[well].items() if top <= depth_ft]
    if not candidates:
        return None
    return max(candidates, key=lambda pair: pair[1])[0]


# Correlation chart - depth downward, one line per formation across wells.
well_names = list(formation_tops.keys())
x = list(range(len(well_names)))

fig, ax = plt.subplots(figsize=(10, 6))
for formation in ["Benin", "Agbada", "Akata", "E3000"]:
    xs = [i for i, w in enumerate(well_names) if formation in formation_tops[w]]
    ys = [formation_tops[w][formation] for w in well_names if formation in formation_tops[w]]
    ax.plot(xs, ys, marker="o", linewidth=2, label=formation)

ax.set_xticks(x)
ax.set_xticklabels(well_names)
ax.set_xlabel("Well")
ax.set_ylabel("Depth (ft)")
ax.invert_yaxis()
ax.legend()
ax.set_title("Formation tops correlation - OML 58")
plt.tight_layout()
plt.show()
