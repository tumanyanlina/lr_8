from src.math_utils import add

def test_add_simple_numbers():
    result = add(5, 7)
    assert result == 12

def test_add_one_and_one():
    result = add(1, 1)
    assert result == 2