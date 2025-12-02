from fuel import gauge,convert
import pytest
def test_fuel_percent():
    assert gauge(1/2)==f"{50}%"
    assert convert(1/4)==25


def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        1 / 0
