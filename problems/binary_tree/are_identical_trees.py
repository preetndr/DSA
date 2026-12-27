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
# Return True iff the two trees are structurally identical and hold the
# same node values.
def isSameTree(p, q):
    if p is None and q is None:
        return True

    if p is None or q is None:
        return False

    return (
        p.val == q.val and isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
    )


data = sys.stdin.read().split()
ptr = 0

n1 = int(data[ptr])
ptr += 1
nodes1 = [data[ptr + i] for i in range(n1)]
ptr += n1

n2 = int(data[ptr])
ptr += 1
nodes2 = [data[ptr + i] for i in range(n2)]
ptr += n2

p = buildTree(nodes1)
q = buildTree(nodes2)

ans = isSameTree(p, q)
print("true" if ans else "false")
