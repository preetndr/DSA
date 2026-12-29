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
# For every column, from the leftmost to the rightmost, return a pair:
# (value of the visible node, number of hidden nodes in this column).
def topView(root):
    q = deque([[root, 0]])
    value = {}
    hidden = {}
    min_col = 0
    max_col = 0

    while q:
        lvl_len = len(q)

        for _ in range(lvl_len):
            pair = q.popleft()
            node = pair[0]
            col = pair[1]

            if node.left:
                q.append([node.left, col - 1])
            if node.right:
                q.append([node.right, col + 1])

            min_col = min(min_col, col)
            max_col = max(max_col, col)

            if value.setdefault(col, node.val) == node.val:
                hidden[col] = 0
            else:
                hidden[col] += 1

    ret = []
    for i in range(min_col, max_col + 1):
        ret.append([value[i], hidden[i]])

    return ret


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n

root = buildTree(nodes)
for value, hidden in topView(root):
    print(value, hidden)
