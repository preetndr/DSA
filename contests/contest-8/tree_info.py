import sys
from collections import deque


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def buildTree(nodes):
    if not nodes or nodes[0] == "null":
        return None

    root = TreeNode(int(nodes[0]))
    q = deque([root])

    i = 1
    while q and i < len(nodes):
        cur = q.popleft()

        if nodes[i] != "null":
            cur.left = TreeNode(int(nodes[i]))
            q.append(cur.left)
        i += 1

        if i < len(nodes) and nodes[i] != "null":
            cur.right = TreeNode(int(nodes[i]))
            q.append(cur.right)
        i += 1

    return root


# Implement only this function.
# Return four integers in this order: size, height (in nodes),
# number of leaf nodes, number of non-leaf nodes.
def treeInfo(root):
    height = 1
    size = 0
    leaves = 0

    def solve(root, h):
        nonlocal height, size, leaves

        if root is None:
            return

        if root.right is None and root.left is None:
            leaves += 1
        size += 1
        height = max(height, h)
        solve(root.left, h + 1)
        solve(root.right, h + 1)

    solve(root, height)
    non_leaf = size - leaves

    return (size, height, leaves, non_leaf)


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n
sys.setrecursionlimit(n + 1000)
root = buildTree(nodes)
print(*treeInfo(root))
