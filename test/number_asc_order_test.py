import pytest

from src.custom_stack_class import CustomStack
from src.number_asc_order import NumberAscOrder


def test_sort_should_return_ascending_list_from_stack_with_six_numbers():
    cut = NumberAscOrder()
    stack = CustomStack(6)

    for number in [33, 8, 44, 2, 29, 11]:
        stack.push(number)

    result = cut.sort(stack)

    assert result == [2, 8, 11, 29, 33, 44]


def test_sort_should_return_empty_list_when_stack_is_empty():
    cut = NumberAscOrder()
    stack = CustomStack(6)

    result = cut.sort(stack)

    assert result == []


def test_sort_should_raise_value_error_for_none_stack():
    cut = NumberAscOrder()

    with pytest.raises(ValueError):
        cut.sort(None)


def test_sort_should_raise_type_error_for_invalid_parameter():
    cut = NumberAscOrder()

    with pytest.raises(TypeError):
        cut.sort([1, 2, 3])


def test_sort_should_work_with_mocked_custom_stack(mocker):
    cut = NumberAscOrder()
    stack = mocker.Mock(spec=CustomStack)

    stack.is_empty.side_effect = [False, False, False, True]
    stack.pop.side_effect = [30, 10, 20]

    result = cut.sort(stack)

    assert result == [10, 20, 30]
    assert stack.pop.call_count == 3
