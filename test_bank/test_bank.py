from bank import value


def test_hstring():
    assert value("How are you doing")
    assert value("Hi are you alright")


def test_hello():
     assert value(" Hello how are you doing")
     assert value("Hello are you alright")


def test_greeting():
     assert value("What's up")
     assert value("Are you alright")
