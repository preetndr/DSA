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


def left_boundary(root, ans):

    if root is None:
        return ans

    if root.left is None and root.right is None:
        return ans

    ans.append(root.val)

    left_boundary(root.left, ans)
    if root.left is None:
        left_boundary(root.right, ans)

    return ans


def right_boundary(root, ans):

    if root is None:
        return ans

    if root.left is None and root.right is None:
        return ans

    right_boundary(root.right, ans)
    if root.right is None:
        right_boundary(root.left, ans)

    ans.append(root.val)

    return ans


def bottom_boundary(root, ans):
    if root is None:
        return ans

    if root.left is None and root.right is None:
        ans.append(root.val)
        return ans

    bottom_boundary(root.left, ans)
    bottom_boundary(root.right, ans)

    return ans


# Implement only this function.
# Return the anti-clockwise boundary traversal of the binary tree
# (root, left boundary, leaves left-to-right, right boundary) as a list.
def boundary(root):
    if root is None:
        return []

    left = left_boundary(root.left, [])
    right = right_boundary(root.right, [])
    bottom_left = bottom_boundary(root.left, [])
    bottom_right = bottom_boundary(root.right, [])
    return [root.val] + left + bottom_left + bottom_right + right


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
sys.setrecursionlimit(n + 100)
root = buildTree(nodes)
ans = boundary(root)
print(" ".join(map(str, ans)))
