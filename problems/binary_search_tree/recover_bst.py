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
# Exactly two nodes of the binary search tree had their values swapped by
# mistake. Recover the tree by swapping them back, without changing its
# structure. The function returns nothing -- fix the tree in place.
def recoverTree(root):
    first = None
    second = None
    previous = None

    def solve(root):
        nonlocal first, second, previous
        if root is None:
            return False

        swapped = solve(root.left)
        if swapped:
            return True

        if previous and previous.val > root.val and first is None:
            first = previous  # In sorted bst in ascending order in order to be invalid a bigger val has to be somewhere in front so we take the previous val since it is bigger than root.val
            second = root  # Taking second = root, as the smaller misplaced element in case no other misplaced smaller is to be found later after going through the entire bst. And if this root is the second element and we do not take it here there will be no chance again to get this element again since we will be traversing ahead with previous pointer.
        elif previous and previous.val > root.val and first:
            second = root  # since this is the second misplaced element after first is recorded, this is the smaller element that have been misplaced in the tree with the bigger element found earlier in its position.
            return True
        previous = root

        solve(root.right)

    solve(root)
    first.val, second.val = second.val, first.val


data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr])
ptr += 1
nodes = [data[ptr + i] for i in range(n)]
sys.setrecursionlimit(n + 1000)
root = buildTree(nodes)
recoverTree(root)
print(serialize(root))
