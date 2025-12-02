
from numb3rs import validate

def test_singlevalue():
    assert validate("1.2.3.0") == True
    assert validate("1.2.3.0")== True

def test_multivalue():
    assert validate("134.90.1.0") ==True
    assert validate("275.275.275.0")==False

def test_words():
    assert validate("cat") ==False
    assert validate("dog") ==False
