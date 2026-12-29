# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        chars1 = ""
        chars2 = ""
        curr1 = l1
        while curr1 is not None:
            chars1 += str(curr1.val)
            curr1 = curr1.next
        curr2 = l2
        while curr2 is not None:
            chars2 += str(curr2.val)
            curr2 = curr2.next
        
        rchars1 = ""
        rchars2 = ""
        for i in chars1:
            rchars1 = i + rchars1
        for i in chars2:
            rchars2 = i + rchars2
        print(rchars1)
        print(rchars2)
        numsum = int(rchars1) + int(rchars2)
        print(numsum)
        charnumsum = str(numsum)

        rcharnumsum = ""
        for i in charnumsum:
            rcharnumsum = i + rcharnumsum
        print(rcharnumsum)
        dummy = want = ListNode(0)
        for i in range(0, len(rcharnumsum)):
            if i == len(rcharnumsum) - 1:
                want.val = int(rcharnumsum[i])
                want = want.next
            else:
                want.next = ListNode(0)
                want.val = int(rcharnumsum[i])
                want = want.next
        
        return dummy