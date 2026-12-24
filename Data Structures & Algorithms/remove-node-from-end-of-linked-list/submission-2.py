# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return head
        pointer1 = pointer2 = head
        for i in range(n):
            pointer2 = pointer2.next

        # handle list length = 1 or 2 
        if not pointer2:
            if not head.next:
                head = None
            else:
                head = head.next
        else:
            while pointer2.next:
                pointer1 = pointer1.next
                pointer2 = pointer2.next
            pointer1.next = pointer1.next.next
        return head

        
