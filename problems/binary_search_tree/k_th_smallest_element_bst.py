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
# Return the k-th smallest value (1-indexed) in the BST.
def kthSmallest(root, k):
    ans = None
    count = 0

    def solve(root, k):
        nonlocal ans, count

        if root is None:
            return

        solve(root.left, k)
        if ans is not None:
            return

        count += 1
        if k == count:
            ans = root.val
            return

        solve(root.right, k)

    solve(root, k)

    return ans


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n
k = int(data[ptr])
ptr += 1
sys.setrecursionlimit(n + 1000)
root = buildTree(nodes)
print(kthSmallest(root, k))
