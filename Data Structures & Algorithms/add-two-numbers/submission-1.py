# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # l1 and l2 as linked lists
        # head of l1 and head of l2 would add together
        # they can be different lengths, so we would go until both of them are exhausted (reach None)
        # create a new linked list
        # edge case where the sum can be > 9
        adder = 0
        head = ListNode(0, None)
        prev = head
        while l1 and l2:
            if l1.val + l2.val + adder > 9:
                value = l1.val + l2.val + adder - 10
                curr = ListNode(value, None)
                adder = 1
            else:
                value = l1.val + l2.val + adder
                curr = ListNode(value, None)
                adder = 0
            l1 = l1.next
            l2 = l2.next
            prev.next = curr
            prev = curr
        
        while l1:
            if l1.val + adder > 9:
                curr = ListNode(0, None)
                adder = 1
            else:
                value = l1.val + adder
                curr = ListNode(value, None)
                adder = 0
            l1 = l1.next
            prev.next = curr
            prev = curr
        while l2:
            if l2.val + adder > 9:
                curr = ListNode(0, None)
                adder = 1
            else:
                value = l2.val + adder
                curr = ListNode(value, None)
                adder = 0
            l2 = l2.next
            prev.next = curr
            prev = curr
        if adder == 1:
            curr = ListNode(1, None)
            prev.next = curr
            prev = curr
        return head.next
            
            


            