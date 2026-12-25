# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visit = set()
        point = head
        while point:
            if point in visit:
                return True
            visit.add(point)
            point = point.next
        return False