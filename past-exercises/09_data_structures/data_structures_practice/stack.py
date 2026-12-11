"""Stack (LIFO) built from linked nodes, without lists, dicts or tuples."""


class Node:
    """One element of the stack: a value and a link to the node below it."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class Stack:
    """Last In, First Out: the last value pushed is the first one popped."""

    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, value):
        """Put a new node on top; the old top becomes the node below it."""
        self.top = Node(value, self.top)
        self.size += 1

    def pop(self):
        """Remove the top node and return its value."""
        if self.top is None:
            raise IndexError("pop from an empty stack")
        removed = self.top
        self.top = removed.next
        self.size -= 1
        return removed.value

    def is_empty(self):
        return self.top is None

    def print_structure(self):
        """Print every value from top to bottom, e.g. 'Top -> 3 -> 2 -> 1'."""
        if self.top is None:
            print("Stack is empty")
            return
        text = "Top"
        current = self.top
        while current is not None:
            text += f" -> {current.value}"
            current = current.next
        print(text)


if __name__ == "__main__":
    stack = Stack()
    for number in range(1, 4):
        stack.push(number)
    stack.print_structure()
    print(f"Popped: {stack.pop()}")
    stack.print_structure()
