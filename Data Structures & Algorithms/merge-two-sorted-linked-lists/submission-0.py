# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        head = ListNode()
        curr = head



        while list1 and list2:
            if list1.val >= list2.val:
                #set the pointer then move the pointer
                curr.next = list2 
                curr = curr.next 
                list2 = list2.next
            else:
                curr.next = list1 
                curr = curr.next 
                list1 = list1.next


        #edge case there might be items that are left over because they are uneven, so we would just esetially set

        if list1:
            curr.next = list1
        else:
            curr.next = list2

        return head.next