# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        mid = head
        fast = head
        while fast and fast.next:
            mid = mid.next
            fast = fast.next.next
        second = mid.next
        mid.next = None
        prev = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        dummy = ListNode()
        res = dummy
        l = head
        r = prev
        count = 0
        while l and r:
            if count % 2 == 0:
                dummy.next = l
                l = l.next
            else:
                dummy.next = r
                r = r.next
            dummy = dummy.next
            count += 1
        if l:
            dummy.next = l
        if r:
            dummy.next = r
        head = res.next
        
        
        
        
