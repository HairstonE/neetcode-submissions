# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverse(self, head: ListNode) -> ListNode:
        prev = None
        node = head
        while head:
            temp = head.next
            head.next = prev
            prev = head
            head = temp
        
        return (prev, node)

    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        start, end = head, head
        dummy = ListNode(0, head)
        before = dummy
        for _ in range(left - 1):
            before = before.next
        start = before.next
        end = start
        for _ in range(right - left):
            end = end.next
        after = end.next
        end.next = None
        before.next = None
        start, end = self.reverse(start)
        before.next = start
        end.next = after
        return dummy.next

        # Save before nodes
        # Save after nodes
        # Disconnect Before from Start node
        # Disconnect ENd node from After nodes
        # Reverse Start Node -> returns end node
        # before -> end ... -> start -> after
