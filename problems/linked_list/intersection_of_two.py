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

    def kth_from_end(self, k: int):

        # If length is maintained. Or Two Pass method. Find the length in 1st pass and then traverse upto n - k in 2nd pass
        # count = 1
        # while node:
        #     if count == self.length - k + 1:
        #         return node.val
        #     node = node.next
        #     count += 1
        # return None

        # One pass method when length is now known before hand.
        if k <= 0:
            return None

        slow = fast = self.head
        count = 1
        while fast and count < k:
            fast = fast.next
            count += 1

        if fast is None:
            return None

        while fast.next:
            slow = slow.next
            fast = fast.next

        return slow.val

    def find_middle(self):
        if self.head is None:
            return None

        slow = fast = self.head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        return slow.val

    def get_intersection_node(self, head_B) -> Node:
        node_A = self.head
        node_B = head_B

        if node_A is None or node_B is None:
            return None

        while node_A is not node_B:
            node_A = node_A.next
            node_B = node_B.next

            if node_A is node_B is None:
                return None

            if node_A is None:
                node_A = head_B
            if node_B is None:
                node_B = self.head

        return node_A


def main():
    data = list(map(int, sys.stdin.read().split()))

    C = data[2]
    A = data[0] - C
    B = data[1] - C

    List_A = data[3 : 3 + A]
    List_B = data[3 + A : 3 + A + B]
    List_C = data[3 + A + B :]

    LL_A = LinkedList(List_A)
    LL_B = LinkedList(List_B)
    LL_C = LinkedList(List_C)

    if LL_A.head is None:
        LL_A.head = LL_C.head
    else:
        LL_A.tail.next = LL_C.head

    if LL_B.head is None:
        LL_B.head = LL_C.head
    else:
        LL_B.tail.next = LL_C.head

    intercept_node = LL_A.get_intersection_node(LL_B.head)
    sys.stdout.write(str(intercept_node.val) if intercept_node else "NULL")


main()
