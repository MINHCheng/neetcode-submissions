class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        res = [-float('inf')] * k
        for num in nums:
            if num > res[0]:
                heapq.heappop(res) 
                heapq.heappush(res, num)

        for _ in range(k):
            if res[0] != -float('inf'):
                break
            heapq.heappop(res)

        return res[0]