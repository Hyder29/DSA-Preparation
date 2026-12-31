
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head):
    previous = None
    current = head

    while current:
        next_node = current.next

        current.next = previous
        previous = current
        current = next_node

    return previous


# Helper function to create linked list
def create_linked_list(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# Helper function to print linked list
def print_linked_list(head):
    while head:
        print(head.val, end=" -> ")
        head = head.next
    print("None")


# Test cases
head1 = create_linked_list([1, 2, 3, 4, 5])
print_linked_list(reverse_list(head1))

head2 = create_linked_list([1, 2])
print_linked_list(reverse_list(head2))

head3 = create_linked_list([])
print_linked_list(reverse_list(head3))
