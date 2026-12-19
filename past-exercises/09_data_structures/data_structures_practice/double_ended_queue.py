"""Double Ended Queue built from doubly linked nodes, without lists, dicts or tuples."""


class DequeNode:
    """One element of the deque, linked to the nodes before and after it."""

    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoubleEndedQueue:
    """Values can be added and removed at both ends in constant time."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def push_left(self, value):
        """Add a node at the beginning (left end)."""
        node = DequeNode(value)
        if self.head is None:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
        self.size += 1

    def push_right(self, value):
        """Add a node at the end (right end)."""
        node = DequeNode(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self.size += 1

    def pop_left(self):
        """Remove the first node and return its value."""
        if self.head is None:
            raise IndexError("pop_left from an empty deque")
        removed = self.head
        self.head = removed.next
        if self.head is None:
            self.tail = None
        else:
            self.head.prev = None
        self.size -= 1
        return removed.value

    def pop_right(self):
        """Remove the last node and return its value."""
        if self.tail is None:
            raise IndexError("pop_right from an empty deque")
        removed = self.tail
        self.tail = removed.prev
        if self.tail is None:
            self.head = None
        else:
            self.tail.next = None
        self.size -= 1
        return removed.value

    def is_empty(self):
        return self.head is None

    def print_structure(self):
        """Print every value from left to right, e.g. '1 <-> 2 <-> 3'."""
        if self.head is None:
            print("Deque is empty")
            return
        text = str(self.head.value)
        current = self.head.next
        while current is not None:
            text += f" <-> {current.value}"
            current = current.next
        print(text)


if __name__ == "__main__":
    deque = DoubleEndedQueue()
    deque.push_right(2)
    deque.push_right(3)
    deque.push_left(1)
    deque.print_structure()
    print(f"pop_left: {deque.pop_left()}, pop_right: {deque.pop_right()}")
    deque.print_structure()
