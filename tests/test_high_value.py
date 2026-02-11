from lib.high_value import HighValue

def test_first_value_is_higher():
    highValue = HighValue(10, 5)
    assert highValue.get_highest() == "First value is higher"

def test_second_value_is_higher():
    highValue = HighValue(4, 9)
    assert highValue.get_highest() == "Second value is higher"

def test_values_are_equal():
    highValue = HighValue(7, 7)
    assert highValue.get_highest() == "Values are equal"

def test_add_to_first():
    highValue = HighValue(5, 10)
    highValue.add(10, "first")
    assert highValue.value_first == 15
    assert highValue.value_second == 10

def test_add_to_second():
    highValue = HighValue(5, 10)
    highValue.add(5, "second")
    assert highValue.value_second == 15
    assert highValue.value_first == 5