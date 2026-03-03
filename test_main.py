from main import calculate_fine

import pytest


def test_negative_days():
    assert calculate_fine(-5) == 0


def test_within_7_days():
    assert calculate_fine(7) == 0


def test_just_after_7_days():
    assert calculate_fine(8) == 10


def test_between_8_and_14_days():
    assert calculate_fine(10) == 30


def test_at_14th_day():
    assert calculate_fine(14) == 70


def test_above_14_days():
    assert calculate_fine(15) == 90


def test_max_fine():
    assert calculate_fine(100) == 500


def test_type_error_string():
    with pytest.raises(TypeError):
        calculate_fine("10")


def test_type_error_none():
    with pytest.raises(TypeError):
        calculate_fine(None)