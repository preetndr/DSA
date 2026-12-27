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


# Implement only the two functions below.


# Return the inorder predecessor of p: the node with the largest value smaller
# than p.val, or None if p holds the smallest value in the tree.
def inorderPredecessor(root, p):
    pred = None

    def find_max(root):
        if root is None:
            return None

        while root.right:
            root = root.right
        return root

    def solve(root):
        nonlocal pred, p

        if root is None:
            return

        if root.val < p.val:
            pred = root
            solve(root.right)
        elif root.val > p.val:
            solve(root.left)
        else:
            left_max = find_max(root.left)
            pred = left_max if left_max else pred

    solve(root)
    return pred


# Return the inorder successor of p: the node with the smallest value greater
# than p.val, or None if p holds the largest value in the tree.
def inorderSuccessor(root, p):
    succ = None

    def find_min(root):
        if root is None:
            return None
        while root.left:
            root = root.left
        return root

    def solve(root):
        nonlocal succ, p

        if root is None:
            return

        if root.val < p.val:
            solve(root.right)
        elif root.val > p.val:
            succ = root
            solve(root.left)
        else:
            min_right = find_min(root.right)
            succ = min_right if min_right else succ

    solve(root)
    return succ


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n
pv = int(data[ptr])
ptr += 1

root = buildTree(nodes)
p = findNode(root, pv)
sys.setrecursionlimit(n + 1000)
pred = inorderPredecessor(root, p)
succ = inorderSuccessor(root, p)
print(pred.val if pred is not None else -1, succ.val if succ is not None else -1)
