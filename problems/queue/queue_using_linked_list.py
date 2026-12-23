import sys


class Node:
    def __init__(self, val=None, next=None):
        self.val = val
        self.next = next


class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def push(self, x):
        node = Node(x)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = self.tail.next

        self.length += 1

    def pop(self):
        val = -1

        if self.head is not None:
            val = self.head.val

            self.head = self.head.next

            self.length -= 1

        if self.head is None:
            self.tail = None

        return val

    def front(self):
        return self.head.val if self.head else -1

    def back(self):
        return self.tail.val if self.tail else -1

    def empty(self):
        return self.head is None

    def size(self):
        return self.length


def main():
    data = sys.stdin.buffer.read().split()
    ptr = 0

    q = int(data[ptr])
    ptr += 1

    que = Queue()

    out = []

    for _ in range(q):
        op = data[ptr]
        ptr += 1

        if op == b"push":
            x = int(data[ptr])
            ptr += 1
            que.push(x)
            out.append("null")
        elif op == b"pop":
            out.append(str(que.pop()))
        elif op == b"front":
            out.append(str(que.front()))
        elif op == b"back":
            out.append(str(que.back()))
        elif op == b"empty":
            out.append("true" if que.empty() else "false")
        else:  # size
            out.append(str(que.size()))

    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
