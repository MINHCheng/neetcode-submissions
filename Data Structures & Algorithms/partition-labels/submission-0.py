class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        count = 0
        cur = {s[0] : True}
        res = []

        for i in range(len(s)):
            count += 1
            if s[i] not in cur:
                cur[s[i]] = True
            for letter in list(cur):
                if letter not in s[i+1: len(s)]:
                    del cur[letter]
            if not cur:
                res.append(count)
                count = 0
        return res