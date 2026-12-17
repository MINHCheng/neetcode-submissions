class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # create a mapping node.loc : [index_edge, destination]
        # minhHeap bfs (allow for last point pickup) along with visited (cycle detection)

        adj = defaultdict(list)
        for i, (o, d) in enumerate(edges):
            adj[o].append((i, d))
            adj[d].append((i, o))
        
        minHeap = [(-1, edges[0][0])]
        heapq.heapify(minHeap)
        remove = -float('inf') 
        visited = set()
        while minHeap:
            index, current = heapq.heappop(minHeap)
            if current in visited:
                if index > remove:
                    remove = index    
                continue
            visited.add(current)
            for i, d in adj[current]:
                if i == index:
                    continue
                heapq.heappush(minHeap, (i,d))
        return edges[remove]
