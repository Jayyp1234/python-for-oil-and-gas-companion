casing_program = [
    ("Conductor",    36,     192, "X-52",  500),
    ("Surface",      20,      94, "K-55",  2800),
    ("Intermediate", 13.375,  68, "L-80",  6500),
    ("Production",    9.625,  47, "L-80",  9800),
    ("Liner",         7,      29, "P-110", 12400),
]


def casing_at_depth(depth_ft):
    candidates = [row for row in casing_program if row[4] >= depth_ft]
    if not candidates:
        return None
    return min(candidates, key=lambda row: row[4])[0]


for d in (4000, 9500, 12000, 300):
    print(f"At {d:>6,} ft → {casing_at_depth(d)}")
