class Solution:
    def isHappy(self, n: int) -> bool:
        dp = []
        def dfs(n):
            if n in dp:
                return False
            dp.append(n)
            sums = 0
            while n:
                tmp = n % 10
                sums += tmp ** 2
                n = n // 10
        
            if sums == 1:
                return True

            return dfs(sums)    
        return dfs(n)