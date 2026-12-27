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
# Return whether the binary tree is a valid Binary Search Tree.


def isValidBST(root):
    previous = float("-inf")

    def solve(root):
        nonlocal previous
        if root is None:
            return True

        left = solve(root.left)
        if root.val <= previous:
            return False
        previous = root.val
        right = solve(root.right)

        return left and right

    return solve(root)


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
sys.setrecursionlimit(n + 100)
root = buildTree(nodes)
ans = isValidBST(root)
print("true" if ans else "false")
