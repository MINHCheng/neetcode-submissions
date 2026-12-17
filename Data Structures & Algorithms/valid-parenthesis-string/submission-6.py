class Solution:
    def checkValidString(self, s: str) -> bool:
        openPara = '('
        closePara = ')'
        wild = '*'
        cache = {}
        def check(i, stack):
            if stack < 0:
                return False
            if (i, stack) in cache:
                return cache[(i,stack)]
            if i == len(s):
                if stack:
                    return False
                else:
                    return True
            if s[i] == openPara:
                cache[(i, stack)] = check(i+1, stack+1)
                return cache[(i, stack)]
            elif s[i] == closePara and stack:
                cache[(i, stack)] = check(i+1, stack-1)
                return cache[(i, stack)]
            elif s[i] == wild:
                cache[(i, stack)] = (
                                    check(i+1, stack) 
                                    or check(i+1, stack-1) 
                                    or check(i+1, stack+1)
                                    )
                return cache[(i, stack)]
            else:
                cache[(i, stack)] = False
                return cache[(i, stack)]
        return check(0, 0)