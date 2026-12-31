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


# OPTIMIZED APPROACH -> BINARY SEARCH
# Maintain a tails array in which each element is checked if the new element is greater than all the elements in the array then append it. Otherwise replace the first value that is greater or equal to the new number.

        tails = []

        for num in nums:
            left = 0
            right = len(tails)

            while left < right:
                mid = (left + right) // 2

                if tails[mid] > target:
                    right = mid
                else:
                    left = mid + 1
            
            if left == len(tails):
                tails.append(num)
            else:
                tails[left] = num

        return len(tails)

        