class Solution:
    def secondHighest(self, s: str) -> int:
        seen = [False] * 10
        for c in s:
            if c.isdigit():
                seen[ord(c) - 48] = True
        found = False
        for d in range(9, -1, -1):
            if seen[d]:
                if found:
                    return d
                found = True
        return -1