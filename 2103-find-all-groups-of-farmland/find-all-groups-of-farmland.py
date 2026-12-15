class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        res = []
        for i in range(m):
            row = land[i]
            up = land[i - 1] if i else None
            for j in range(n):
                if row[j] and (j == 0 or not row[j - 1]) and (i == 0 or not up[j]):
                    r, c = i, j
                    while c + 1 < n and row[c + 1]:
                        c += 1
                    while r + 1 < m and land[r + 1][j]:
                        r += 1
                    res.append([i, j, r, c])
        return res