class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        def half(cur, exp):
            if exp < 0:
                cur = 1/cur
                exp = -exp
            if exp == 1:
                return cur

            if exp % 2 == 1:
                return cur * half(cur, exp-1)
            else:
                cur *= cur
                return half(cur, exp // 2)
        return half(x, n)