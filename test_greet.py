from greet import greet


def test_greet():
    assert greet("World") == "Hello, World!"


def test_greet_other_name():
    assert greet("Alice") == "Hello, Alice!"
