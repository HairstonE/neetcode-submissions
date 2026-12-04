# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverse(self, node):
        prev = None
        while node:
            temp = node.next
            node.next = prev
            prev = node
            node = temp

        return prev

    def reorderList(self, head: Optional[ListNode]) -> None:
        res = dummy = ListNode(-1)
        if not head or not head.next: return

        slow, fast = head, head.next

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None

        first = head
        second = self.reverse(second)
        
        while first and second:
            dummy.next = first
            first = first.next
            dummy = dummy.next
            dummy.next = second
            second = second.next
            dummy = dummy.next

        if second: 
            dummy.next = second

        head = res.next
