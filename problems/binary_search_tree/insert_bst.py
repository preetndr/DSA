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


# Serialize a tree to its level-order (BFS) form: values separated by single
# spaces, "null" for a missing child, trailing "null"s trimmed. Empty -> "".
def serialize(root):
    if root is None:
        return ""
    out = []
    q = deque([root])
    while q:
        nd = q.popleft()
        if nd is None:
            out.append("null")
            continue
        out.append(str(nd.val))
        q.append(nd.left)
        q.append(nd.right)
    while out and out[-1] == "null":
        out.pop()
    return " ".join(out)


# Implement only this function.
# Insert val into the BST and return the root of the modified tree.
def insertIntoBST(root, val):
    if root is None:
        return TreeNode(val)

    if val < root.val:
        root.left = insertIntoBST(root.left, val)
    elif val > root.val:
        root.right = insertIntoBST(root.right, val)

    return root


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
val = int(data[ptr + n])
sys.setrecursionlimit(n + 1000)
root = buildTree(nodes)
res = insertIntoBST(root, val)
print(serialize(res))
