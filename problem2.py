from collections import deque


class Node:
    """A single node of a binary tree."""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build_tree():
    #          15
    #        /    \
    #      10      25
    #     /  \    /  \
    #    4   12  20   30
    #   / \
    #  2   6
    root = Node(15)
    root.left = Node(10)
    root.right = Node(25)
    root.left.left = Node(4)
    root.left.right = Node(12)
    root.right.left = Node(20)
    root.right.right = Node(30)
    root.left.left.left = Node(2)
    root.left.left.right = Node(6)
    return root


def size(node):
    """Number of nodes in the tree rooted at node (recursive)."""
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)


def height(node):
    """Height in EDGES; empty tree -> -1, single node -> 0."""
    if node is None:
        return -1
    left_height = height(node.left)
    right_height = height(node.right)
    return 1 + max(left_height, right_height)


def iterative_size(root):
    """Number of nodes, computed without recursion (level-order walk + counter)."""
    if root is None:
        return 0
    count = 0
    queue = deque([root])
    while queue:
        node = queue.popleft()
        count += 1
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return count


if __name__ == "__main__":
    root = build_tree()
    print("size =", size(root))
    print("height =", height(root))
    print("iterative_size =", iterative_size(root))
