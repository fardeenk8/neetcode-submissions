class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if len(s) != len(t):
        #     return False

        # freq_s = {}
        # freq_t = {}

        # for char in s:
        #     freq_s[char] = freq_s.get(char, 0) + 1

        # for char in t:
        #     freq_t[char] = freq_t.get(char, 0) + 1

        # if freq_s == freq_t:
        #     return True
        # return False

        if len(s) != len(t):
            return False

        freq = {}
        

        for char in s:
            freq[char] = freq.get(char, 0) + 1

        for char in t:
            freq[char] = freq.get(char, 0) - 1

        for value in freq.values():
            if value != 0:
                return False
        return True
        