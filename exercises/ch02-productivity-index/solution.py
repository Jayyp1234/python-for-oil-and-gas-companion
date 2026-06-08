def productivity_index(oil_rate, reservoir_pressure, flowing_pressure):
    if flowing_pressure >= reservoir_pressure:
        raise ValueError(
            f"flowing_pressure ({flowing_pressure} psi) must be below "
            f"reservoir_pressure ({reservoir_pressure} psi)"
        )
    J = oil_rate / (reservoir_pressure - flowing_pressure)
    aof = J * reservoir_pressure
    return J, aof


J, aof = productivity_index(1200, 4500, 2800)
print(f"J   = {J:.4f} bopd/psi")
print(f"AOF = {aof:,.1f} bopd")
