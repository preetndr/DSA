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
# Return True if there are two different nodes in the BST whose values add up
# to k, otherwise return False.
# def findTarget(root, k):
#     s = set()

#     def check(root, k):
#         if root is None:
#             return False

#         if k - root.val in s:
#             return True
#         s.add(root.val)

#         return check(root.left, k) or check(root.right, k)

#     return check(root, k)


def findTarget(root, k):
    l = []

    def in_order(root):
        if root is None:
            return

        in_order(root.left)
        l.append(root.val)
        in_order(root.right)

    in_order(root)
    left = 0
    right = len(l) - 1

    while left < right:
        if l[right] < k - l[left]:
            left += 1
        elif l[right] > k - l[left]:
            right -= 1
        else:
            return True

    return False


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
ptr += n
k = int(data[ptr])
ptr += 1
sys.setrecursionlimit(n + 1000)
root = buildTree(nodes)
print("true" if findTarget(root, k) else "false")
