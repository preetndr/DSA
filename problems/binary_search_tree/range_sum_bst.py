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
# Return the sum of the values of all nodes whose value is inside the
# inclusive range [low, high].
def rangeSumBST(root, low, high):

    if root is None:
        return 0

    if root.val < low:
        return rangeSumBST(root.right, low, high)
    if root.val > high:
        return rangeSumBST(root.left, low, high)

    return (
        root.val
        + rangeSumBST(root.left, low, high)
        + rangeSumBST(root.right, low, high)
    )


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n
low = int(data[ptr])
ptr += 1
high = int(data[ptr])
ptr += 1
sys.setrecursionlimit(n + 1000)
root = buildTree(nodes)
print(rangeSumBST(root, low, high))
