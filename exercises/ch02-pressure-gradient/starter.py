def pressure_gradient(pore_pressure_psi, tvd_ft):
    # TODO: compute gradient and classify; return (gradient, classification)
    pass


print(pressure_gradient(4200, 10000))   # Underpressured at 0.420 psi/ft
print(pressure_gradient(6800, 11500))   # Overpressured  at ~0.591 psi/ft
print(pressure_gradient(1600,  5000))   # Underpressured at 0.320 psi/ft
