class Node:
    """A single node of a binary search tree."""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    """Binary Search Tree built from scratch."""

    def __init__(self):
        self.root = None

    # ---------- INSERT ----------
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)                    # empty spot found
        if key < node.data:
            node.left = self._insert(node.left, key)
        elif key > node.data:
            node.right = self._insert(node.right, key)
        # key == node.data -> duplicate, ignored
        return node

    # ---------- SEARCH ----------
    def search(self, key):
        node = self.root
        while node is not None:
            if key == node.data:
                return True
            node = node.left if key < node.data else node.right
        return False

    # ---------- DELETE ----------
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.data:
            node.left = self._delete(node.left, key)
        elif key > node.data:
            node.right = self._delete(node.right, key)
        else:
            # Case 1 & 2: zero or one child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # Case 3: two children -> use inorder successor
            successor = self._min_value_node(node.right)
            node.data = successor.data
            node.right = self._delete(node.right, successor.data)
        return node

    # ---------- INORDER ----------
    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.data)
        self._inorder(node.right, result)


if __name__ == "__main__":
    bst = BST()
    for key in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
        bst.insert(key)
    print(bst.inorder())     # line A
    print(bst.search(35))    # line B
    print(bst.search(99))    # line C
    bst.delete(20)           # leaf
    bst.delete(40)           # two children
    print(bst.inorder())     # line D
