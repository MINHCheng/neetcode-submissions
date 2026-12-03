class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        visited = set()
        if not grid:
            return None
        
        minHeap = []
        heapq.heappush(minHeap, (grid[0][0], 0, 0))

        while minHeap:
            position, row, col = heapq.heappop(minHeap)
            if row == len(grid)-1 and col == len(grid[0])-1:
                return position
            
            directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
            for r, c in directions:
                if (row + r in range(len(grid)) 
                and col + c in range(len(grid[0])) 
                and (row + r, col + c) not in visited):
                    visited.add((row+r, col+c))

                    heapq.heappush(minHeap, (max(grid[row+r][col+c], position), row+r, col+c))

            