"""Binary search tree built from linked nodes, without lists, dicts or tuples."""


class TreeNode:
    """One element of the tree, with links to its left and right children."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryTree:
    """Smaller values go to the left subtree, equal or bigger to the right."""

    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, value):
        """Walk down from the root and attach a new leaf in its sorted place."""
        new_node = TreeNode(value)
        self.size += 1
        if self.root is None:
            self.root = new_node
            return
        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

    def is_empty(self):
        return self.root is None

    def print_structure(self):
        """Print the tree turned 90 degrees: root on the left, right child on top.

        Each level adds 4 spaces of indentation, e.g. for 5, 3, 8:
                8
            5
                3
        """
        if self.root is None:
            print("Tree is empty")
            return
        self._print_node(self.root, 0)

    def _print_node(self, node, depth):
        # Right subtree first so it appears above its parent.
        if node is None:
            return
        self._print_node(node.right, depth + 1)
        print("    " * depth + str(node.value))
        self._print_node(node.left, depth + 1)


if __name__ == "__main__":
    tree = BinaryTree()
    tree.insert(8)
    tree.insert(3)
    tree.insert(10)
    tree.insert(1)
    tree.insert(6)
    tree.insert(14)
    tree.print_structure()
