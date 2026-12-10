class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #djikistra algorithm
        #1. get all zero point and add to a minHeap ((r, c), value)
        minheap = []
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    heapq.heappush(minheap, (0, (r,c)))
        
        visited = set()
        while minheap:
            value, points = heapq.heappop(minheap)
            r, c = points[0], points[1]
            if grid[r][c] == -1 or (r,c) in visited:
                continue
            
            visited.add((r,c))
            grid[r][c] = value
            
            for horiz, verti in [(0,1), (0,-1), (1,0), (-1,0)]:
                if ((0 <= r + horiz < len(grid)) and  
                (0 <= c + verti < len(grid[0])) and 
                (horiz + r, verti + c) not in visited):
                    heapq.heappush(minheap,(value + 1, (horiz + r, verti + c)))



        #2. loop until the list heap is empty and points that could be visited are visited