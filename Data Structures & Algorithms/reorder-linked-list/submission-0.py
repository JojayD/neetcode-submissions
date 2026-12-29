# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow,fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next
        
        second = slow.next # this gets the second half because it stops right before the cut 
        prev = None 
        slow.next = None # this cuts off the linked list

        while second:
            next_node = second.next
            second.next = prev
            prev = second
            second = next_node
        
        first, second = head, prev

        while second:
            tmp1,tmp2 = first.next, second.next
            first.next = tmp2
            second.next = first
            first,second = tmp1, tmp2


