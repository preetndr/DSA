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


def findNode(root, val):
    st = [] if root is None else [root]
    while st:
        nd = st.pop()
        if nd.val == val:
            return nd
        if nd.left is not None:
            st.append(nd.left)
        if nd.right is not None:
            st.append(nd.right)
    return None


# Implement only this function.
# Return the lowest common ancestor of the nodes p and q in the given binary
# search tree (a node may be a descendant of itself).
def lowestCommonAncestor(root, p, q):

    if root is None:
        return None

    return (
        lowestCommonAncestor(root.left, p, q)
        if p.val < root.val and q.val < root.val
        else lowestCommonAncestor(root.right, p, q)
        if p.val > root.val and q.val > root.val
        else root
    )


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n
pv = int(data[ptr])
ptr += 1
qv = int(data[ptr])
ptr += 1
sys.setrecursionlimit(n + 1000)
root = buildTree(nodes)
p = findNode(root, pv)
q = findNode(root, qv)

print(lowestCommonAncestor(root, p, q).val)
