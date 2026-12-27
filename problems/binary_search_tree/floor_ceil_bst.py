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


# Implement only these functions.
# findFloor: return the largest value in the BST that is <= x, or -1 if there is none.
# findCeil:  return the smallest value in the BST that is >= x, or -1 if there is none.
def findFloor(root, x):
    floor = -1

    def solve(root, x):
        nonlocal floor
        if root is None:
            return

        if x < root.val:
            solve(root.left, x)
        elif x > root.val:
            floor = root.val
            solve(root.right, x)
        else:
            floor = root.val
            return

    solve(root, x)
    return floor


def findCeil(root, x):
    ceil = -1

    def solve(root, x):
        nonlocal ceil
        if root is None:
            return

        if x < root.val:
            ceil = root.val
            solve(root.left, x)
        elif x > root.val:
            solve(root.right, x)
        else:
            ceil = root.val
            return

    solve(root, x)
    return ceil


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n
x = int(data[ptr])
ptr += 1
sys.setrecursionlimit(n + 1000)
root = buildTree(nodes)
print(findFloor(root, x), findCeil(root, x))
