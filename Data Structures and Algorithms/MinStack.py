class MinStack:
    def __init__(self):
        # TODO: two empty lists
        self.stack = []
        self.min_stack = []

    def push(self, val):
        # TODO: push val onto stack
        # TODO: push the new minimum onto min_stack
        #       (val if min_stack is empty, otherwise the smaller of val and min_stack's top)
        


    def pop(self):
        # TODO: pop from BOTH stacks
        self.stack.pop()
        self.min_stack.pop()

    def top(self):
        # TODO: return the top of stack
        return self.stack[-1]

    def getMin(self):
        # TODO: return the top of min_stack