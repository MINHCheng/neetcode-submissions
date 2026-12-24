class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = [0] * 26
        cooldown = deque()
        ready = []
        for t in tasks:
            freq[ord(t) - ord('A')]+=1
        for f in freq:
            if f > 0:
                heapq.heappush(ready, -f)
        count = 0
        while ready or cooldown:
            count += 1
            if ready:
                front = -heapq.heappop(ready)
                front -= 1
                if front > 0: cooldown.append((front, count + n))
            if cooldown and cooldown[0][1] == count:
                    f, c = cooldown.popleft()
                    heapq.heappush(ready, -f)
        return count