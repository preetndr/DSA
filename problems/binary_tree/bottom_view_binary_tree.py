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
# Return the bottom view of the binary tree (left to right) as a list.
def bottomView(root):
    if root is None:
        return []

    q = deque([[root, 0]])
    cols = {}

    min_col = float("inf")
    max_col = float("-inf")

    while q:
        front = q[0]
        node = front[0]
        col = front[1]

        if node.left is not None:
            q.append([node.left, col - 1])
        if node.right is not None:
            q.append([node.right, col + 1])

        cols.setdefault(col, []).append(node.val)

        min_col = min(min_col, col)
        max_col = max(max_col, col)

        q.popleft()

    ans = []

    for i in range(min_col, max_col + 1):
        ans.append(cols[i][-1])
    return ans


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]

root = buildTree(nodes)
ans = bottomView(root)
print(" ".join(map(str, ans)))
