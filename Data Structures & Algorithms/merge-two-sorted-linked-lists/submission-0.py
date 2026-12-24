# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1
        
        current1, current2 = list1, list2
        head = ListNode()
        pointer = head
        while current1 or current2:
            if not current1:
                pointer.next = current2
                break
            elif not current2:
                pointer.next = current1
                break
            else:
                if current1.val <= current2.val:
                    pointer.next = current1
                    current1 = current1.next
                    pointer = pointer.next
                else:
                    pointer.next = current2
                    current2 = current2.next
                    pointer = pointer.next
        return head.next