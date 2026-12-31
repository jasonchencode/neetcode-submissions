# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # two pointers
        first = head
        count = 1
        while count < n:
            first = first.next
            count += 1
        prev, second = None, head
        while first.next:
            prev = second
            first = first.next
            second = second.next
        if prev:
            prev.next = second.next
        else:
            return second.next
            
        return head
        
        


            
