# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        new = ListNode()
        dummy = new
        curr1 = list1
        curr2 = list2
        while curr1 and curr2 is not None:
            if curr1.val <= curr2.val:
                new.next = curr1
                curr1 = curr1.next
            else:
                new.next = curr2
                curr2 = curr2.next
            new = new.next

        new.next = curr1 or curr2

        return dummy.next