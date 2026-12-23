class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = {}

        for char in s1:
            s1_count[char] = s1_count.get(char, 0) + 1

        window_size = len(s1)

        window_count = {}

        for i in range(window_size):
            char = s2[i]
            window_count[char] = window_count.get(char, 0) + 1


        if s1_count == window_count:
            return True

        for left in range(len(s2) - window_size):
            outgoing = s2[left]
            window_count[outgoing] -= 1

            if window_count[outgoing] == 0:
                del window_count[outgoing]
            
            incoming = s2[left + window_size]
            window_count[incoming] = window_count.get(incoming, 0) + 1

            if s1_count == window_count:
                return True

        return False


            
        