import pytest

from vrng.logic import generate_number, is_success


def test_generate_number_returns_value_between_1_and_100() -> None:
    for _ in range(1000):
        result = generate_number()
        assert 1 <= result <= 100


@pytest.mark.parametrize(
    ("draw", "threshold", "expected"),
    [
        (1, 50, True),
        (50, 50, True),
        (51, 50, False),
        (100, 50, False),
        (1, 1, True),
        (2, 1, False),
        (100, 100, True),
    ],
)
def test_is_success(
    draw: int,
    threshold: int,
    expected: bool,
) -> None:
    assert is_success(draw, threshold) is expected


@pytest.mark.parametrize("draw", [0, 101])
def test_is_success_rejects_invalid_draw(draw: int) -> None:
    with pytest.raises(ValueError):
        is_success(draw, 50)


@pytest.mark.parametrize("threshold", [0, 101])
def test_is_success_rejects_invalid_threshold(threshold: int) -> None:
    with pytest.raises(ValueError):
        is_success(50, threshold)
