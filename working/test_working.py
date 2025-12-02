from working import convert
import pytest

def test_convert():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9 AM to 6 PM") == "09:00 to 18:00"

def test_convert_night():
    assert convert("9 PM to 5 AM") == "21:00 to 05:00"
    assert convert("9 PM to 6 AM") == "21:00 to 06:00"

def test_convert_fullday():
    assert convert("9 PM to 5 PM") == "21:00 to 17:00"
    assert convert("9 PM to 6 PM") == "21:00 to 18:00"

def test_invalid():
    with pytest.raises(ValueError):
        convert("09:00 to 17:00")  # Missing AM/PM
    with pytest.raises(ValueError):
        convert("9AM to 5PM")      # Missing spaces
    with pytest.raises(ValueError):
        convert("9:00 AM - 5:00 PM")  # Wrong separator
    with pytest.raises(ValueError):
        convert("12:60 AM to 5 PM")   # Invalid minutes
    with pytest.raises(ValueError):
        convert("13 AM to 5 PM")      # Invalid hour

