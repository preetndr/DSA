import sys


# Implement only the class below.
# push(x)   -- add x to the back of the queue.
# pop()     -- remove and return the front element; -1 if empty.
# reverse() -- reverse the order of the whole queue.
# All operations must run in O(1).


class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class ReversibleQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.rev = False

    def push(self, x):
        node = Node(x)

        if self.head is None:
            self.head = node
        elif self.rev:
            self.tail.left = node
            node.right = self.tail
        else:
            self.tail.right = node
            node.left = self.tail

        self.tail = node

    def pop(self):
        if self.head is None:
            return -1

        val = self.head.val
        if self.head is self.tail:
            self.head = None
            self.tail = None
        elif self.rev:
            self.head = self.head.left
            self.head.right = None
        else:
            self.head = self.head.right
            self.head.left = None

        return val

    def reverse(self):
        self.rev = not self.rev
        self.head, self.tail = self.tail, self.head


def main():
    data = sys.stdin.buffer.read().split()
    ptr = 0

    q = int(data[ptr])
    ptr += 1

    que = ReversibleQueue()

    out = []

    for _ in range(q):
        op = data[ptr]
        ptr += 1

        if op == b"push":
            x = int(data[ptr])
            ptr += 1
            que.push(x)
        elif op == b"pop":
            out.append(str(que.pop()))
        else:  # reverse
            que.reverse()

    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
