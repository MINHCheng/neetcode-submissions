class Solution:
    def partition(self, s: str) -> List[List[str]]:
        #recurse over diferent l and r indices attempting to find palindrome

        res = []
        part = []
        def ispalindrome(l, r):
            while(l < r):
                if s[l] != s[r]:
                    return False
                l+=1
                r-=1
            return True

        def dfs(i):
            if i >= len(s):
                res.append(part.copy())
                return
            for j in range(i, len(s)):
                if ispalindrome(i, j):
                    part.append(s[i:j+1])
                    dfs(j+1)
                    part.pop()
        dfs(0)
        return res