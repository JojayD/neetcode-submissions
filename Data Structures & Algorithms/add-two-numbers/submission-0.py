# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        n_h = ListNode()
        curr = n_h
        carry = 0
        while l1 and l2:
            add = l1.val + l2.val + carry
            carry = add // 10
            curr.next = ListNode(val=add%10)
            curr = curr.next
            #go to the next
            l1 = l1.next
            l2=l2.next

        
        while l1:
            add = l1.val + carry
            carry = add // 10
            
            curr.next = ListNode(val=add%10)
            curr=curr.next
            
            l1=l1.next
        while l2:
            add = l2.val + carry
            carry = add // 10
            
            curr.next = ListNode(val=add%10)
            curr=curr.next
            
            l2=l2.next

        if carry:
            curr.next = ListNode(val=carry)
        
        return n_h.next