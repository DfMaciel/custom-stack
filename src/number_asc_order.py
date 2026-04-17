from src.custom_stack_class import CustomStack


class NumberAscOrder:

    def sort(self, stack):
        if stack is None:
            raise ValueError("stack must not be None")

        if not isinstance(stack, CustomStack):
            raise TypeError("stack must be an instance of CustomStack")

        ordered_numbers = []
        while not stack.is_empty():
            ordered_numbers.append(stack.pop())

        ordered_numbers.sort()
        return ordered_numbers
