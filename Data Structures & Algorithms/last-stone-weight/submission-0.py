class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        def search(remaining):
            remaining.sort(reverse=True)
            if len(remaining) == 1:
                return remaining[0]
            if len(remaining) == 0:
                return 0
            if remaining[0] > remaining[1]:
                return search([remaining[0]-remaining[1]] + remaining[2:])
            if remaining[0]==remaining[1]:
                return search(remaining[2:])
        return search(stones)
        
