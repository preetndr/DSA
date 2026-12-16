import sys


class Node:
    def __init__(self, val=None):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self, iterable=None):
        self.head = None
        self.length = 0
        if iterable is not None:
            self.create_list(iterable)

    def create_list(self, iterable) -> None:
        tail = self.head
        for val in iterable:
            node = Node(val)
            if self.head is None:
                self.head = node
            else:
                tail.next = node
            self.length += 1
            tail = node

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

    def delete_node(self, pos) -> Node:
        if pos <= 0 or self.head is None:
            return None

        rm_node = None

        if pos == 1:
            rm_node = self.head
            self.head = self.head.next
            return rm_node

        count = 2
        prev_node = self.head
        while prev_node and count < pos:
            prev_node = prev_node.next
            count += 1

        if prev_node.next:
            rm_node = prev_node.next
            prev_node.next = prev_node.next.next

        return rm_node

    def delete_middle(self) -> Node:
        if self.head is None:
            return None

        slow_node = self.head
        fast_node = self.head

        while fast_node.next and fast_node.next.next:
            slow_node = slow_node.next
            fast_node = fast_node.next.next

        if slow_node is self.head:
            self.head = self.head if fast_node.next else None
        elif fast_node.next is None:
            # Here the slow_node is the target_mode (middle_node) for odd length
            slow_node.val = slow_node.next.val

        # Here slow_node is previous node for even length. This step also happens for odd length case
        slow_node.next = slow_node.next.next

        return self.head


def main():
    data = list(map(int, sys.stdin.read().split()))

    ll = LinkedList(data[1:])

    node = ll.delete_middle()

    ans = []
    while node:
        ans.append(str(node.val))
        node = node.next
    sys.stdout.write(" ".join(ans))


main()
