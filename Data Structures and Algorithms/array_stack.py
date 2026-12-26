class Empty(Exception):
    """Raised when you try to look at or remove from an empty stack."""
    pass


class ArrayStack:
    def __init__(self):
        # TODO: create an empty list called self._data
        self._data = []
        #._ attribute name means that this is private meaning that only the class can access it
        #encapsulation

    def __len__(self):
        # TODO: return how many items are in the stack
        return len(self._data)

    def is_empty(self):
        # TODO: return True if the stack has no items
        if len(self._data) == 0:
            return True
        else:
            return False

    def push(self, e):
        # TODO: add e to the top (the end of the list)
        self._data.append(e)

    def top(self):
        # TODO: if the stack is empty → raise Empty("Stack is empty")
        # TODO: otherwise return the top item WITHOUT removing it
        if self.is_empty():
            raise Empty("Stack is empty")
        else:
            return self._data[-1]

    def pop(self):
        # TODO: if the stack is empty → raise Empty("Stack is empty")
        # TODO: otherwise remove the top item AND return it
        if self.is_empty():
            raise Empty("Stack is empty")
        else:
            return self._data.pop()