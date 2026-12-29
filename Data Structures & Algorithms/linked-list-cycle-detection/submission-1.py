# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        curr = head
        fast = head.next.next

        if fast == None:
            return False

        while curr and fast:

            if curr == fast:
                return True
            curr = curr.next
            fast = fast.next.next

        return False 