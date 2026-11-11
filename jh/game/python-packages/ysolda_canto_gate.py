"""Pure eligibility gate for the isolated Ysolda night-song scene."""

def eligible(*, node, block, alive, free, present, urgent, seen):
    """Return true only for the first safe visit to Ciudadela's refuge at night."""
    return bool(
        node == "barrio_refugiados"
        and block == "noche"
        and alive
        and free
        and present
        and not urgent
        and not seen
    )
