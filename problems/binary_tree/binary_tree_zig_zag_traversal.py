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


# ================= STUDENT FUNCTION =================
def zigzagLevelOrder(root):
    if root is None:
        return []
    q = [root]

    ans = []
    flip = False
    while q:
        lvl = []
        lvl_size = len(q)
        for _ in range(lvl_size):
            front = q[0]
            lvl.append(front.val)
            if front.left is not None:
                q.append(front.left)
            if front.right is not None:
                q.append(front.right)
            q = q[1:]
        ans.append(lvl if not flip else lvl[::-1])
        flip = not flip

    return ans


# ====================================================

data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]

root = buildTree(nodes)
ans = zigzagLevelOrder(root)

out = []
for level in ans:
    out.append(" ".join(map(str, level)))
sys.stdout.write("\n".join(out) + ("\n" if out else ""))
