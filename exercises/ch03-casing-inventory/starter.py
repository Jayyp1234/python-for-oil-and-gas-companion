casing_program = [
    # TODO: 5 tuples in the order (name, od_in, weight_lb_ft, grade, setting_depth_ft)
]


def casing_at_depth(depth_ft):
    """Return the name of the deepest casing whose setting depth ≥ depth_ft."""
    # TODO
    pass


print(casing_at_depth(4000))    # → "Intermediate"
print(casing_at_depth(9500))    # → "Production"
print(casing_at_depth(12000))   # → "Liner"
