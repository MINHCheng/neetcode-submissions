class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        #1. use a minHeap to pop up the best point
        #2. prob will be O(n!)
        minHeap = [(0, (points[0][0], points[0][1]))]
        heapq.heapify(minHeap)
        visit = set()
        res = 0
        while minHeap:
            distance, coor = heapq.heappop(minHeap)
            x1, y1 = coor
            if (x1, y1) in visit:
                continue
            visit.add((x1, y1))
            res += distance
            for p in points:
                x2 = p[0]
                y2 = p[1]
                if (x2, y2) not in visit:
                    curDistance = abs(x2-x1) + abs(y2-y1)
                    heapq.heappush(minHeap, (curDistance, (x2, y2)))
        return res
                