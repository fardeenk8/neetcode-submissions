class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

# dp[i] = length of the LIS ending at index i, includes all the elements in the array that are less than i.
# dp[i] = max(dp[i], dp[j]+1) whenever j < i or nums[j] < nums[i]
# In order to maintain a LIS for any element in the given array, all the previous values must be strictly smaller than the current i value. 
        dp = [1] * len(nums)    #every element can form increasing subsequence of length 1 by itself. 

        for i in range(len(nums)):  # Selects the element whose LIS we are calculating
            for j in range(i):  # Checks all the previous element before i
                if nums[j] < nums[i]:   # if previous element smaller
                    dp[i] = max(dp[i], dp[j] + 1)   # Update our current best using dp[j] + 1.

        return max(dp)  # return the max element from dp array.

        