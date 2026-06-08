inputs = [
    ("Normal drilling",     200, 10.0,  8000),
    ("High-pressure zone",  500, 14.0, 12000),
    ("Shallow well",        100,  8.6,  3500),
]

def scenario(name, ps, mw, tvd):
    hydro = 0.052 * mw * tvd
    bhp = ps + hydro
    return {
        "name": name,
        "bhp": bhp,
        "hydro": hydro,
        "hydro_pct": hydro / bhp * 100,
    }

scenarios = [scenario(*row) for row in inputs]
for row in scenarios:
    print(f"{row['name']:<20} BHP={row['bhp']:.0f} psi  hydro={row['hydro_pct']:.1f}%")
