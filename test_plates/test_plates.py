from plates import is_valid

def test_punctuation():
    assert is_valid("CS%$")
    assert is_valid("Pd%$")

def test_zero():
    assert is_valid("CS03")
    assert is_valid("PA09")

def test_order():
    assert is_valid("CS9E")
    assert is_valid("PS16P")

def test_valid():
    assert is_valid("CS50")
    assert is_valid("PRO45")
