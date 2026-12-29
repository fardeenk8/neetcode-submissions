class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp = [float("inf")] * (amount + 1)

        # dp[0] = 0

        # for coin in coins:
        #     for x in range(coin, amount + 1):
        #         dp[x] = min(dp[x], dp[x - coin] + 1)

        # return dp[amount] if dp[amount] != float('inf') else -1

        memo = {}

        def dfs(amount):
            if amount == 0:
                return 0
            
            if amount in memo:
                return memo[amount]

            res = 1e9
            for coin in coins:
                if amount - coin >= 0:
                    res = min(res, 1 + dfs(amount - coin))

            memo[amount] = res

            return res
        minCoins = dfs(amount)
        return -1 if minCoins >= 1e9 else minCoins

        