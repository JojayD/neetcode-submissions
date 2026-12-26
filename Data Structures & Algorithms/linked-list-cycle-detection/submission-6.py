# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        
        if head == None:
            return False


        curr = head
        fast = head.next

     
        while curr and fast:

            if curr == fast:
                return True
            curr = curr.next
            if fast.next == None:
                break
            else:
                fast = fast.next.next

        return False 