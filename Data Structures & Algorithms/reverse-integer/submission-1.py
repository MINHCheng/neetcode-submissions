class Solution:
    def reverse(self, x: int) -> int:
        MAX = 2**31 -1
        res = 0
        neg = False
        if x < 0:
            neg = True
            x = abs(x)

        while x !=0:
            if res > MAX // 10 or (neg and res > (MAX + 1 )//10):
                return 0
            else:
                rem = x % 10
                x = x // 10
                res = res *10 + rem
        return res if not neg else -res