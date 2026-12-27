class Solution:
    def rob(self, nums: List[int]) -> int:

        def rob_linear(houses):
            n = len(houses)

            if n == 0:
                return 0

            if n == 1:
                return houses[0]

            dp = [0] * n

            dp[0] = houses[0]
            dp[1] = max(houses[0], houses[1])

            for i in range(2, n):
                rob = dp[i-2] + houses[i]
                skip = dp[i-1]

                dp[i] = max(skip, rob)

            return dp[n-1]

        n = len(nums)

        if n == 1:
            return nums[0]

        case1 = rob_linear(nums[:-1])
        case2 = rob_linear(nums[1:])

        return max(case1, case2)



        