"""Tests for stack.py, double_ended_queue.py and binary_tree.py."""

import io
import unittest
from unittest.mock import patch

from binary_tree import BinaryTree
from double_ended_queue import DoubleEndedQueue
from stack import Stack


def printed_output(structure):
    """Return what structure.print_structure() writes to the console."""
    with patch("sys.stdout", new_callable=io.StringIO) as output:
        structure.print_structure()
    return output.getvalue()


class TestStack(unittest.TestCase):
    def setUp(self):
        self.stack = Stack()

    def test_push_adds_on_top(self):
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(3)
        self.assertEqual(printed_output(self.stack), "Top -> 3 -> 2 -> 1\n")
        self.assertEqual(self.stack.size, 3)

    def test_pop_returns_last_pushed(self):
        self.stack.push("a")
        self.stack.push("b")
        self.assertEqual(self.stack.pop(), "b")
        self.assertEqual(self.stack.pop(), "a")
        self.assertTrue(self.stack.is_empty())

    def test_print_empty_stack(self):
        self.assertEqual(printed_output(self.stack), "Stack is empty\n")

    def test_pop_empty_stack_raises(self):
        with self.assertRaises(IndexError):
            self.stack.pop()


class TestDoubleEndedQueue(unittest.TestCase):
    def setUp(self):
        self.deque = DoubleEndedQueue()

    def test_push_left_and_push_right(self):
        self.deque.push_right(2)
        self.deque.push_right(3)
        self.deque.push_left(1)
        self.assertEqual(printed_output(self.deque), "1 <-> 2 <-> 3\n")
        self.assertEqual(self.deque.size, 3)

    def test_pop_left_and_pop_right(self):
        self.deque.push_right(1)
        self.deque.push_right(2)
        self.deque.push_right(3)
        self.assertEqual(self.deque.pop_left(), 1)
        self.assertEqual(self.deque.pop_right(), 3)
        self.assertEqual(printed_output(self.deque), "2\n")

    def test_popping_last_node_clears_both_ends(self):
        self.deque.push_left("only")
        self.assertEqual(self.deque.pop_right(), "only")
        self.assertIsNone(self.deque.head)
        self.assertIsNone(self.deque.tail)
        self.deque.push_right("again")
        self.assertEqual(printed_output(self.deque), "again\n")

    def test_print_empty_deque(self):
        self.assertEqual(printed_output(self.deque), "Deque is empty\n")

    def test_pop_left_empty_raises(self):
        with self.assertRaises(IndexError):
            self.deque.pop_left()

    def test_pop_right_empty_raises(self):
        with self.assertRaises(IndexError):
            self.deque.pop_right()


class TestBinaryTree(unittest.TestCase):
    def setUp(self):
        self.tree = BinaryTree()

    def test_insert_places_smaller_left_and_bigger_right(self):
        self.tree.insert(5)
        self.tree.insert(3)
        self.tree.insert(8)
        self.assertEqual(self.tree.root.value, 5)
        self.assertEqual(self.tree.root.left.value, 3)
        self.assertEqual(self.tree.root.right.value, 8)

    def test_print_shows_every_level(self):
        self.tree.insert(8)
        self.tree.insert(3)
        self.tree.insert(10)
        self.tree.insert(1)
        self.tree.insert(6)
        self.tree.insert(14)
        expected = (
            "        14\n"
            "    10\n"
            "8\n"
            "        6\n"
            "    3\n"
            "        1\n"
        )
        self.assertEqual(printed_output(self.tree), expected)
        self.assertEqual(self.tree.size, 6)

    def test_duplicate_goes_to_the_right(self):
        self.tree.insert(5)
        self.tree.insert(5)
        self.assertEqual(self.tree.root.right.value, 5)

    def test_print_empty_tree(self):
        self.assertEqual(printed_output(self.tree), "Tree is empty\n")


class TestNoCompoundTypes(unittest.TestCase):
    """The assignment forbids lists, dicts, tuples and collections."""

    def test_source_files_do_not_use_forbidden_types(self):
        import ast
        import os

        folder = os.path.dirname(os.path.abspath(__file__))
        forbidden_nodes = (ast.List, ast.Dict, ast.Tuple, ast.ListComp, ast.DictComp)
        for file_name in ("stack.py", "double_ended_queue.py", "binary_tree.py"):
            with open(os.path.join(folder, file_name), encoding="utf-8") as file:
                tree = ast.parse(file.read())
            for node in ast.walk(tree):
                with self.subTest(file=file_name, line=getattr(node, "lineno", None)):
                    self.assertNotIsInstance(node, forbidden_nodes)
                    if isinstance(node, (ast.Import, ast.ImportFrom)):
                        self.fail(f"{file_name} imports a module")
                    if isinstance(node, ast.Name):
                        self.assertNotIn(node.id, ("list", "dict", "tuple", "set"))


if __name__ == "__main__":
    unittest.main()
