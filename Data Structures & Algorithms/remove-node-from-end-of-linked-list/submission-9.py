# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        counter = head
        length = 0
        while counter is not None:
            counter = counter.next
            length += 1
        
        removal = length - n
        curr = head
        idx = 0
        prev = None
        while curr is not None:
            if idx == removal:
                if curr.next is not None and prev is not None:
                    prev.next = curr.next
                    curr = curr.next
                    break
                elif curr.next is not None and prev is None:
                    return curr.next
                elif curr.next is None and prev is not None:
                    prev.next = None 
                    break
                elif prev is None and curr.next is None:
                    head = None
                    break
            else:
                prev = curr
                curr = curr.next
            idx += 1
        return head
        