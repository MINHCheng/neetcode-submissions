class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)
        for s, d, p in flights:
            adj[s].append((d,p))

        minHeap = []
        visit = {i:float('inf') for i in range(n)}
        minHeap.append((0, src, 0))
        while minHeap:
            tot, pos, stops = heapq.heappop(minHeap)
            if pos == dst: return tot
            if stops > k: continue
            if visit[pos] < stops: continue
            visit[pos]=stops
            for d, p in adj[pos]:
                heapq.heappush(minHeap,(tot+p,d,stops+1))
        return -1