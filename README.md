# Module 7 – Binary Trees and Binary Search Trees (BST)

Hands-on lab solutions for **Module 7: Advanced Data Structures**.
All trees and the BST are implemented **from scratch** in Python — no tree or BST libraries are imported.

## How to Run

Requires Python 3. Run each problem from the repository folder:

```bash
python problem1.py
python problem2.py
python problem3.py
```

## Files

| File | Problem | Description |
|------|---------|-------------|
| `problem1.py` | Problem 1: Tree Traversals | Builds the given binary tree and prints its inorder, preorder, postorder, and level-order traversals. |
| `problem2.py` | Problem 2: Height & Size Toolkit | Computes the tree's size and height (edges convention) recursively, plus an iterative size using a level-order walk with a counter. |
| `problem3.py` | Problem 3: BST from Scratch | A complete `BST` class with `insert`, `search`, `delete`, and `inorder`. Duplicates are ignored on insert. |

## Tree Used in Problems 1 and 2

```
          15
        /    \
      10      25
     /  \    /  \
    4   12  20   30
   / \
  2   6
```

## Problem 1: Tree Traversals

**Output:**

```
Inorder: 2 4 6 10 12 15 20 25 30
Preorder: 15 10 4 2 6 12 25 20 30
Postorder: 2 6 4 12 10 20 30 25 15
Level-order: 15 10 25 4 12 20 30 2 6
```

- **Inorder** (Left → Root → Right) — recursive
- **Preorder** (Root → Left → Right) — recursive
- **Postorder** (Left → Right → Root) — recursive
- **Level-order** (breadth-first) — iterative, using a queue

## Problem 2: Height & Size Toolkit

**Output:**

```
size = 9
height = 3
iterative_size = 9
```

- `size(node)` — counts nodes recursively: `1 + size(left) + size(right)`
- `height(node)` — counts **edges** on the longest root-to-leaf path. An empty tree has height `-1` and a single node has height `0`. The longest path here is 15 → 10 → 4 → 2.
- `iterative_size(root)` — counts nodes without recursion by walking the tree level by level with a queue.

## Problem 3: BST from Scratch

**Driver code** (inside `if __name__ == "__main__":`):

```python
bst = BST()
for key in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
    bst.insert(key)
print(bst.inorder())       # line A
print(bst.search(35))      # line B
print(bst.search(99))      # line C
bst.delete(20)             # leaf
bst.delete(40)             # two children
print(bst.inorder())       # line D
```

**Output:**

```
[20, 30, 35, 40, 45, 50, 60, 70, 80]
True
False
[30, 35, 45, 50, 60, 70, 80]
```

### Methods

- `insert(key)` — goes left if smaller, right if larger; duplicates are ignored.
- `search(key)` — returns `True` if the key exists, otherwise `False`.
- `delete(key)` — handles all three cases:
  1. **Leaf node** — simply removed (e.g., deleting `20`).
  2. **One child** — the node is replaced by its child.
  3. **Two children** — the node's value is replaced by its **inorder successor** (smallest value in its right subtree), and the successor is then deleted. Deleting `40` replaces it with `45`.
- `inorder()` — returns the keys as a list in sorted order.

### Tree Before and After Deletions

```
Before:                    After deleting 20 and 40:

        50                         50
      /    \                     /    \
    30      70                 30      70
   /  \    /  \                  \    /  \
  20   40 60   80                 45 60   80
      /  \                       /
     35   45                    35
```

## Time Complexity (BST)

| Operation | Average | Worst (skewed tree) |
|-----------|---------|---------------------|
| Insert | O(log n) | O(n) |
| Search | O(log n) | O(n) |
| Delete | O(log n) | O(n) |
| Inorder | O(n) | O(n) |
