import pytest
from lib.high_value import HighValue

@pytest.fixture
def builder():
    return HighValue(9, 7)

def test_check_if_first_value_is_highest(builder):
    """Check the state of the highest item"""
    assert builder.get_highest() == "First value is higher"


def test_check_if_add_value_is_working(builder):
    """check if selcetion is first"""
    builder.add(7, "first")
    assert builder.value_first == 16

