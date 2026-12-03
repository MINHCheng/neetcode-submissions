class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = [[]]
        for num in nums:
            for r in res[:]:
                tmp = r + [num]
                if tmp not in res:
                    res.append(tmp)
        return res