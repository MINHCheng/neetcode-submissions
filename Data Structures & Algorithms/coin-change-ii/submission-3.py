class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}
        def dfs(total, prev):
            if (total, prev) in cache:
                return cache[(total, prev)]
            else:
                cache[(total, prev)] = 0

            if total > amount:
                cache[(total, prev)] = 0
                return 0

            if total == amount:
                cache[(total, prev)] = 1
                return 1

            for c in coins:
                if c >= prev:
                    cache[(total, prev)] += dfs(total + c, c)
            return cache[(total, prev)]
        
        return dfs(0, 0)
        