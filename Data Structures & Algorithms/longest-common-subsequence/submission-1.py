class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

# Since this problem has two sequences and we need to compare characters from both.
            # dp[i][j] = LCS length between text1[:i] and text2[:j]
            # dp[3][2] represents text1[:3] (0,1,2 -> excluding 3) & text2[:2] (0,1 -> excluding 2)
# Final answer will be = dp[len(text1)][len(text2)]
        m = len(text1)
        n = len(text2)

        dp = [[0] * (n+1) for _ in range(m+1)]

        for i in range(1, m+1):
            for j in range(1, n+1):
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1

                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
        return dp[m][n] #dp[len(text1)][len(text2)]

        



        