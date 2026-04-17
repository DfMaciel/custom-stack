import pytest

from src.custom_stack_class import CustomStack
from src.custom_stack_class import StackEmptyException
from src.custom_stack_class import StackFullException


def test_new_stack_should_start_empty():
    cut = CustomStack(5)

    assert cut.is_empty() is True
    assert cut.size() == 0


def test_push_one_element_should_update_stack_state():
    element_value = 5.0
    cut = CustomStack(5)

    cut.push(element_value)

    assert cut.is_empty() is False
    assert cut.top() == element_value
    assert cut.size() == 1


def test_pop_should_remove_last_item_in_lifo_order():
    cut = CustomStack(5)
    cut.push(10)
    cut.push(20)

    removed = cut.pop()

    assert removed == 20
    assert cut.top() == 10
    assert cut.size() == 1


def test_pop_should_raise_when_stack_is_empty():
    cut = CustomStack(5)

    with pytest.raises(StackEmptyException):
        cut.pop()


def test_top_should_raise_when_stack_is_empty():
    cut = CustomStack(5)

    with pytest.raises(StackEmptyException):
        cut.top()


def test_push_should_raise_when_stack_is_full():
    cut = CustomStack(2)
    cut.push(1)
    cut.push(2)

    with pytest.raises(StackFullException):
        cut.push(3)