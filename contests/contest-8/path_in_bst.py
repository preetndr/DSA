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
# Return the values on the path from the root to the node with value x,
# including both ends. It is guaranteed that x is present in the BST.
def findPath(root, x):
    path = []
    while root.val != x:
        path.append(root.val)
        if x < root.val:
            root = root.left
        elif x > root.val:
            root = root.right

    path.append(root.val)
    return path


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n

root = buildTree(nodes)
q = int(data[ptr])
ptr += 1
out = []
for _ in range(q):
    x = int(data[ptr])
    ptr += 1
    out.append(" ".join(map(str, findPath(root, x))))
print("\n".join(out))
