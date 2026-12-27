import sys
from collections import deque


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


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
# Given `nums` sorted in strictly increasing order, build a height-balanced
# BST using the mid = (lo + hi) // 2 (left-of-middle) root convention and
# return its root.


def sortedArrayToBST(nums):

    def build(start, end):
        nonlocal nums

        if start > end:
            return None

        mid = (start + end) // 2
        node = TreeNode(nums[mid])

        node.left = build(start, mid - 1)
        node.right = build(mid + 1, end)

        return node

    return build(0, len(nums) - 1)


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nums = [int(data[ptr + i]) for i in range(n)]
sys.setrecursionlimit(n + 1000)
root = sortedArrayToBST(nums)
print(serialize(root))
