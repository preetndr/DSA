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


def find_min(root):
    while root.left:
        root = root.left
    return root.val


# Implement only this function.
# Delete the node whose value equals `key` from the BST and return the new
# root. To delete a node that has two children, replace its value with its
# in-order successor (the smallest value in its right subtree), then delete
# that successor from the right subtree. If `key` is not present, return the
# tree unchanged.
def deleteNode(root, key):
    if root is None:
        return None

    if key < root.val:
        root.left = deleteNode(root.left, key)
    elif key > root.val:
        root.right = deleteNode(root.right, key)
    else:
        if root.left is None and root.right is None:
            return None
        elif root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        else:
            max_val = find_min(root.right)  # find minimum of the right sub tree
            root.val = max_val
            root.right = deleteNode(root.right, max_val)

    return root


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n
key = int(data[ptr])
ptr += 1
sys.setrecursionlimit(n + 1000)
root = buildTree(nodes)
root = deleteNode(root, key)
print(serialize(root))
