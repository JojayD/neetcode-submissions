# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy=ListNode(0,head)
        groupPrev = dummy

        while True:
            kth = self.getKth(groupPrev,k)
            if not kth:
                break
            
            #why bc groupNext is the place where we start the next kth
            groupNext = kth.next
            #why curr is first node in our group, prev is connected to the kth.next the first node technically 
            prev,curr = kth.next, groupPrev.next
            while curr != groupNext:
                tmp = curr.next
                curr.next = prev
                prev=curr
                curr=tmp
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev=tmp

        return dummy.next

    def getKth(self,curr,k):
        while curr and k > 0:
            curr=curr.next
            k-=1
        
        return curr

