class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        cache = {}
        def dfs(i, j):
            #return count
            if (i, j) in cache:
                return cache[(i,j)]
            if word1 == word2:
                cache[(i,j)] = 0
                return 0
            if i >= len(word1):
                cache[(i,j)] = len(word2)-j
                return len(word2)-j
            if j >= len(word2):
                cache[(i,j)] = len(word1) -i
                return cache[(i,j)]
            
            if word1[i] == word2[j]:
                cache[(i,j)]= dfs(i+1, j+1)
                return cache[(i,j)]
            else:
                ins = dfs(i, j+1)
                dele = dfs(i+1, j)
                rep = dfs(i+1, j+1)
                cache[(i,j)] = 1 + min(min(ins, dele), rep)
                return cache[(i,j)]
        return dfs(0, 0)