class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        # dp = [0] * (n+1)

        # dp[0] = 1

        # for i in range(1, n + 1):

        #     if s[i-1] != "0":
        #         dp[i] += dp[i-1]

        #     if i >= 2 and 10 <= int(s[i-2:i]) <= 26:
        #         dp[i] += dp[i-2]

        # return dp[n]

        if n == 0:
            return 0

        prev2 = 1
        prev1 = 1 if s[0] != "0" else 0

        for i in range(2, n + 1):
            curr = 0

            if s[i-1] != "0":
                curr += prev1

            if 10 <= int(s[i-2:i]) <= 26:
                curr += prev2

            prev2 = prev1
            prev1 = curr
        return prev1