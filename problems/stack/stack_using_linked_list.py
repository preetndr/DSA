import sys


class Node:
    def __init__(self, val=None):
        self.val = val
        self.next = None


class Stack:
    def __init__(self, iterable=None):
        self.head = None
        self.length = 0
        if iterable:
            self.create_stack(iterable)

    def create_stack(self, iterable):
        for val in iterable:
            node = Node(val)
            if self.head is None:
                self.head = node
            else:
                node.next = self.head
                self.head = node
            self.length += 1

    def push(self, x):

        node = Node(x)
        node.next = self.head
        self.head = node
        self.length += 1

    def pop(self):

        if self.head is None:
            return -1

        rm_node = self.head
        self.head = self.head.next
        self.length -= 1

        return rm_node.val

    def top(self):

        if self.head is None:
            return -1

        return self.head.val

    def empty(self) -> bool:

        return self.head is None

    def size(self) -> int:
        return self.length


def main():
    data = sys.stdin.buffer.read().split()
    ptr = 0

    q = int(data[ptr])
    ptr += 1

    st = Stack()

    out = []

    for _ in range(q):
        op = data[ptr]
        ptr += 1

        if op == b"push":
            x = int(data[ptr])
            ptr += 1
            st.push(x)
            out.append("null")
        elif op == b"pop":
            out.append(str(st.pop()))
        elif op == b"top":
            out.append(str(st.top()))
        elif op == b"empty":
            out.append("true" if st.empty() else "false")
        else:
            out.append(str(st.size()))

    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


main()
