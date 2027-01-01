# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        #BINARY SEARCH
        left = 1
        right = n
        ans = 0
        while left <= right:
            mid = left + (right - left)//2
            if not isBadVersion(mid):
                ans = mid
                left = mid + 1
            else:
                right = mid - 1

        return ans + 1