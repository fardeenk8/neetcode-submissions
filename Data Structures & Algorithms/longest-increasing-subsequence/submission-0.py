class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

# dp[i] = length of the LIS ending at index i, includes all the elements in the array that are less than i.
# dp[i] = max(dp[i], dp[j]+1) whenever j < i or nums[j] < nums[i]
        dp = [1] * len(nums)

        for i in range(len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)

        