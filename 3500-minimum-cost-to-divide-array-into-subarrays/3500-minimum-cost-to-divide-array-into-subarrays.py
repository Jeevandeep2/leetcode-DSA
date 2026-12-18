class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]
        dp = [0] * (n + 1)
        M = [0] * (n + 1)
        B = [0] * (n + 1)
        q = [0] * (n + 1)
        head, tail = 0, 0
        q[tail] = 0
        tail += 1
        for r in range(1, n + 1):
            x = P[r]
            while tail - head >= 2 and M[q[head + 1]] * x + B[q[head + 1]] <= M[q[head]] * x + B[q[head]]:
                head += 1
            best = M[q[head]] * x + B[q[head]]
            dp[r] = x * C[r] + k * C[n] + best
            M[r] = -C[r]
            B[r] = dp[r] - k * C[r]
            while tail - head >= 2:
                l1, l2 = q[tail - 2], q[tail - 1]
                if (B[r] - B[l1]) * (M[l1] - M[l2]) <= (B[l2] - B[l1]) * (M[l1] - M[r]):
                    tail -= 1
                else:
                    break
            q[tail] = r
            tail += 1
        return dp[n]