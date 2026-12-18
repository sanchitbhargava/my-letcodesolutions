class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        preNum = [0] * (n + 1)
        preCost = [0] * (n + 1)

        for i in range(n):
            preNum[i + 1] = preNum[i] + nums[i]
            preCost[i + 1] = preCost[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                curr = (
                    dp[j]
                    + preNum[i] * (preCost[i] - preCost[j])
                    + k * (preCost[n] - preCost[j])
                )

                dp[i] = min(dp[i], curr)

        return dp[n]