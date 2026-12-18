class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        for i in range(n - 1, -1, -1):
            suffix_cost = pref_cost[n] - pref_cost[i]
            for j in range(i, n):
                subarray_cost = pref_cost[j + 1] - pref_cost[i]
                current_cost = pref_nums[j + 1] * subarray_cost + k * suffix_cost + dp[j + 1]
                if current_cost < dp[i]:
                    dp[i] = current_cost

        return dp[0]
