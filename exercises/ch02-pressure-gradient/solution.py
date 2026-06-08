def pressure_gradient(pore_pressure_psi, tvd_ft):
    gradient = pore_pressure_psi / tvd_ft
    if gradient < 0.433:
        cls = "Underpressured"
    elif gradient <= 0.465:
        cls = "Normal"
    else:
        cls = "Overpressured"
    return gradient, cls


for p, d in [(4200, 10000), (6800, 11500), (1600, 5000)]:
    g, c = pressure_gradient(p, d)
    print(f"{p:>5} psi @ {d:>6,} ft → {g:.4f} psi/ft ({c})")
