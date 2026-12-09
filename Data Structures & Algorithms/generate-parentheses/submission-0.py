class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        dp = {}
        def dfs(o, c, curr):
            if o == n and c == n:
                res.append(curr)
                return 
            if o == n:
                tmp = curr + (')' * (n-c))
                res.append(tmp)
                return
            if o > c:
                tmp = curr + ')'
                c += 1
                dfs(o, c, tmp)
                c-=1
            curr = curr + '('
            o+=1
            dfs(o, c, curr)
            return

            
        dfs(0,0, '')
        return res