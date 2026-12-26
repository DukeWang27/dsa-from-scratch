from array_stack import ArrayStack


def is_matched(expr):
    pairs = {")": "(", "]": "[", "}": "{"}   # closer → its matching opener
    s = ArrayStack()

    for ch in expr:
        if ch in "([{":
            s.push(ch)
        elif ch in ")]}":
            if s.is_empty():
                return False
            # TODO: if the stack is empty → return False
            # TODO: pop the top; if it isn't pairs[ch] → return False
            else:
                top = s.pop()
                if top != pairs[ch]:
                    return False

    # TODO: return True only if the stack is empty
    return s.is_empty()


if __name__ == "__main__":
    tests = ["()", "([]{})", "(]", "([)]", "((", ")"]
    for t in tests:
        print(t, is_matched(t))