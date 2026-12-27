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
# Return the vertical order traversal as a list of lists: one list per column,
# from the leftmost column to the rightmost.
def verticalTraversal(root):
    if root is None:
        return []

    q = [[root, 0, 0]]
    ans = {}
    min_idx = float("inf")
    max_idx = float("-inf")
    while q:
        front = q[0]
        node = front[0]
        row = front[1]
        col = front[2]

        if node.left is not None:
            q.append([node.left, row + 1, col - 1])
        if node.right is not None:
            q.append([node.right, row + 1, col + 1])

        ans.setdefault(col, []).append([node.val, row])
        min_idx = min(min_idx, col)
        max_idx = max(max_idx, col)
        q = q[1:]

    ret = []
    for i in range(min_idx, max_idx + 1):
        ans[i].sort(key=lambda x: (x[1], x[0]))
        ret.append(e[0] for e in ans[i])

    return ret


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]

root = buildTree(nodes)
ans = verticalTraversal(root)
print("\n".join(" ".join(map(str, col)) for col in ans))
