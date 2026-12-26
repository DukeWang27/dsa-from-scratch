class Empty(Exception):
    """Raised when you try to look at or remove from an empty stack."""
    pass


class ArrayStack:
    def __init__(self):
        # TODO: create an empty list called self._data
        self._data = []

    def __len__(self):
        # TODO: return how many items are in the stack
        return len(self._data)

    def is_empty(self):
        # TODO: return True if the stack has no items
        pass

    def push(self, e):
        # TODO: add e to the top (the end of the list)
        pass

    def top(self):
        # TODO: if the stack is empty → raise Empty("Stack is empty")
        # TODO: otherwise return the top item WITHOUT removing it
        pass

    def pop(self):
        # TODO: if the stack is empty → raise Empty("Stack is empty")
        # TODO: otherwise remove the top item AND return it
        pass