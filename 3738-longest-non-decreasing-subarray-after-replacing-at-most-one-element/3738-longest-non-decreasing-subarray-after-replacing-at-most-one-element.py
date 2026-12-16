class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        cur = 1
        carry = 0
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                cur += 1
            else:
                t = cur + 1
                if carry:
                    c = carry + cur
                    if c > t:
                        t = c
                if t > ans:
                    ans = t
                if (cur >= 2 and nums[i - 2] <= nums[i]) or (i + 1 < n and nums[i + 1] >= nums[i] and nums[i - 1] <= nums[i + 1]):
                    carry = cur
                else:
                    carry = 0
                cur = 1
        t = cur + 1
        if carry and carry + cur > t:
            t = carry + cur
        if t > ans:
            ans = t
        return ans if ans < n else n