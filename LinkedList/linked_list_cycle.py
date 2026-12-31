
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False


# Test case 1: List with cycle
node1 = ListNode(3)
node2 = ListNode(2)
node3 = ListNode(0)
node4 = ListNode(-4)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node2

print(has_cycle(node1))

# Test case 2: List without cycle
head = ListNode(1)
head.next = ListNode(2)

print(has_cycle(head))

# Test case 3: Empty list
print(has_cycle(None))
