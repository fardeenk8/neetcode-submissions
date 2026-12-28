class Solution:
    def longestPalindrome(self, s: str) -> str:

# LENGTH OF STRING != LENGTH OF PALINDROME
        # start = 0
        # end = 0

        # def expand(left, right):
        #     while (left >= 0 and right < len(s) and s[left] == s[right]):
        #         left -= 1
        #         right += 1

        #     return left + 1, right - 1

        
        # for i in range(len(s)):
        #     #odd-length palindrome
        #     left1, right1 = expand(i,i)

        #     #even-length palindrome
        #     left2, right2 = expand(i, i + 1)

        #     if right1 - left1 > end - start:
        #         start, end = left1, right1

        #     if right2 - left2 > end - start:
        #         start, end = left2, right2

        # return s[start:end + 1]


# # 2nd Approach :- using DP
# A substring is a palindrome when:
# 1. Its first and last characters match.
# 2. The substring between those characters is also a palindrome.

        n = len(s)

        if n == 0:
            return ""

        dp = [[False] * n for _ in range(n)]

        start = 0
        max_length = 1

        for i in range(n):
            dp[i][i] = True

        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1

                if s[i] == s[j]:
                    if length == 2:
                        dp[i][j] = True
                    else:
                        dp[i][j] = dp[i+1][j-1]

                if dp[i][j] and length > max_length:
                    start = i
                    max_length = length

        return s[start:start + max_length]
                    







        