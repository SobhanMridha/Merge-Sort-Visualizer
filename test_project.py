import pytest
from project import check_empty, check_digits, check_input, Colors


def test_empty():

    assert check_empty("") == True
    assert check_empty("1 2 3 4 5 6") == False
    assert check_empty("cat dog mouse") == False



def test_digits():

    assert check_digits("1, 2, 3, 4, 5") == False
    assert check_digits("cat dog mouse") == False
    assert check_digits("1 2 3 4 5") == [1, 2, 3, 4, 5]



def test_input():

    assert check_input("6 3 2 9 1") == [6, 3, 2, 9, 1]

    with pytest.raises(SystemExit):
        assert check_input("") == f"{Colors.ERROR}Please enter at least one number before starting merge sort.{Colors.END}"

    with pytest.raises(SystemExit):
        assert check_input("1 2 3 4 dog cat") == f"{Colors.ERROR}❌ Invalid input detected. Only numbers are allowed.{Colors.END}"
