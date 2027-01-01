import heapq


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_k_lists(lists):
    min_heap = []

    # Add the first node of every linked list
    for index, node in enumerate(lists):
        if node:
            heapq.heappush(min_heap, (node.val, index, node))

    dummy = ListNode(0)
    current = dummy

    while min_heap:
        value, index, node = heapq.heappop(min_heap)

        current.next = node
        current = current.next

        if node.next:
            heapq.heappush(
                min_heap,
                (node.next.val, index, node.next)
            )

    current.next = None
    return dummy.next


def create_linked_list(values):
    dummy = ListNode(0)
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


def print_linked_list(head):
    while head:
        print(head.val, end=" -> ")
        head = head.next
    print("None")


# Test case 1
lists = [
    create_linked_list([1, 4, 5]),
    create_linked_list([1, 3, 4]),
    create_linked_list([2, 6])
]

result = merge_k_lists(lists)
print_linked_list(result)


# Test case 2
lists = []
result = merge_k_lists(lists)
print_linked_list(result)


# Test case 3
lists = [
    create_linked_list([]),
    create_linked_list([1])
]

result = merge_k_lists(lists)
print_linked_list(result)