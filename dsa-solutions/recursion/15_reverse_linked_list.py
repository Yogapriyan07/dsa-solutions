"""
Problem: Reverse a Linked List (Recursive)
Given the head of a singly linked list, reverse it and return the new head.

Approach: Recurse to the end of the list first. On the way back up,
point each node's next node back to itself, and set the original
next pointer to None.

Time Complexity: O(n)
Space Complexity: O(n) (call stack)
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_list(head.next)
    head.next.next = head
    head.next = None
    return new_head


def build_list(values):
    dummy = ListNode()
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next


def to_list(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    head = build_list([1, 2, 3, 4, 5])
    reversed_head = reverse_list(head)
    print(to_list(reversed_head))  # [5, 4, 3, 2, 1]
