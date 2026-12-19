class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) - sum(cost) < 0:
            return -1
        remaining = [gas[i]- cost[i] for i in range(len(gas))]
        tank = 0
        res = -1
        for i, r in enumerate(remaining):
            tank += r
            if tank < 0:
                tank = 0
                res = -1
                continue 
            elif tank >=0 and res == -1:
                res = i
            else:
                continue
        return res
