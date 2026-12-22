class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        window = {}
        max_frequency = 0
        max_length = 0

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1

            max_frequency = max(max_frequency, window[char])

            # window_length = right - left + 1

            while (right - left + 1) - max_frequency > k:
                window[s[left]] -= 1
                left += 1

            max_length = max(max_length, (right - left + 1))
        return max_length
        