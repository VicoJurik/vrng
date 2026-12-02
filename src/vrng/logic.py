import random


def generate_number() -> int:
    """Generate a random integer between 1 and 100."""
    return random.randint(1, 100)


def is_success(draw: int, threshold: int) -> bool:
    """Return wether the draw succeeds for the given threshold."""
    if not 1 <= draw <= 100:
        raise ValueError("draw must be between 1 and 100")

    if not 1 <= threshold <= 100:
        raise ValueError("threshold must be between 1 and 100")

    return draw <= threshold
