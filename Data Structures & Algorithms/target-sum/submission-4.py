class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}

        def dfs(i, tar):
            if (i, tar) in cache:
                return cache[(i, tar)]
            if i == len(nums) and tar == target:
                return True
            elif i == len(nums):
                return False
            cache[(i, tar)] = dfs(i+1, tar + nums[i]) + dfs(i+1, tar - nums[i])
            return cache[(i, tar)]
        
        return dfs(0, 0)
        