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

    def create_list(self, iterable):
        for val in iterable:
            node = Node(val)
            if self.head is None:
                self.head = node
            else:
                self.tail.next = node
            self.length += 1
            self.tail = node

    def print_list(self):
        node = self.head
        while node:
            sys.stdout.write(f"{node.val} -> ")
            node = node.next
        sys.stdout.write("X")

    # Return the length of the Linked List
    def get_length(self):
        return self.length


def main():
    data = list(map(int, sys.stdin.read().split()))

    ll = LinkedList(data[1:])

    sys.stdout.write(str(ll.get_length()))


main()
