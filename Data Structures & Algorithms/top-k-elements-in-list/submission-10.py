import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        heap = []
        for key, val in c.items():
            if len(heap) == k and heap[0][0] < val:
                heapq.heappop(heap)
                heapq.heappush(heap,(val,key))
            elif len(heap) < k:
                heapq.heappush(heap,(val,key))
        res = []
        for val,key in heap:
            res.append(key)
        return res
        