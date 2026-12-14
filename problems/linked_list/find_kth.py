import sys


class Node:
    def __init__(self, val=None):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self, iterable=None):
        self.head = None
        self.length = 0
        self.tail = None
        if iterable is not None:
            self.create_list(iterable)

    def create_list(self, iterable) -> None:
        for val in iterable:
            node = Node(val)
            if self.head is None:
                self.head = node
            else:
                self.tail.next = node
            self.length += 1
            self.tail = node

    def print_list(self) -> None:
        node = self.head
        while node:
            sys.stdout.write(f"{node.val} -> ")
            node = node.next
        sys.stdout.write("X")

    def get_length(self) -> int:
        return self.length

    def count_x(self, x) -> int:
        count = 0
        node = self.head
        while node:
            count += 1 if node.val == x else 0
            node = node.next

        return count

    def find_min(self):
        if self.head is None:
            return -1

        minimum = float("inf")
        node = self.head
        while node:
            minimum = min(minimum, node.val)
            node = node.next
        return minimum

    def find_kth(self, k: int):
        node = self.head
        count = 1
        while node:
            if count == k:
                return node.val
            count += 1
            node = node.next
        return -1


def main():
    data = list(map(int, sys.stdin.read().split()))

    ll = LinkedList(data[1:-1])

    sys.stdout.write(str(ll.find_kth(data[-1])))


main()
