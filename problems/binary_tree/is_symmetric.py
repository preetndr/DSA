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
# Return whether the binary tree is a mirror of itself (symmetric).
def isSymmetric(p, q):
    if p is None and q is None:
        return True
    if p is None or q is None:
        return False
    return (
        p.val == q.val and isSymmetric(p.left, q.right) and isSymmetric(p.right, q.left)
    )


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]

root = buildTree(nodes)
ans = isSymmetric(root.left, root.right)
print("true" if ans else "false")
