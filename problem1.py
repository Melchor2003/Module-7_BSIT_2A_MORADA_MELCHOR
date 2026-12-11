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


def inorder(node, result):
    if node is None:
        return
    inorder(node.left, result)      # Left
    result.append(node.data)        # Root
    inorder(node.right, result)     # Right


def preorder(node, result):
    if node is None:
        return
    result.append(node.data)        # Root
    preorder(node.left, result)     # Left
    preorder(node.right, result)    # Right


def postorder(node, result):
    if node is None:
        return
    postorder(node.left, result)    # Left
    postorder(node.right, result)   # Right
    result.append(node.data)        # Root


def level_order(root):
    result = []
    if root is None:
        return result
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.data)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


def fmt(values):
    return " ".join(str(v) for v in values)


if __name__ == "__main__":
    root = build_tree()

    in_list, pre_list, post_list = [], [], []
    inorder(root, in_list)
    preorder(root, pre_list)
    postorder(root, post_list)

    print("Inorder:", fmt(in_list))
    print("Preorder:", fmt(pre_list))
    print("Postorder:", fmt(post_list))
    print("Level-order:", fmt(level_order(root)))
