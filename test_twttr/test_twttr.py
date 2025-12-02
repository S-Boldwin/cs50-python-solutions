from twttr import shorten





def test_capital():
    assert shorten("HELLO JACKSTER")
    assert shorten("HOW ARE YOU")

def test_small():
     assert shorten("hello jackster")
     assert shorten("how are you")


