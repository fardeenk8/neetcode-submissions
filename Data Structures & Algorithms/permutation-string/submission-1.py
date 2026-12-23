class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #Edge case condition - s1 > s2 
        if len(s1) > len(s2):
            return False

        s1_count = {}   #create dict for s1

        # Count frequency of characters in s1 string & add to dict
        for char in s1:
            s1_count[char] = s1_count.get(char, 0) + 1

        #Store length of s1
        window_size = len(s1)
        
        # create dict for s2, keeping the same window length as s1
        window_count = {}

        # Iterate through each char in s2 but only for the window_size alloted through s1
        for i in range(window_size):
            char = s2[i]
            window_count[char] = window_count.get(char, 0) + 1

        # Initial window check -> chars available at the start of window s2
        if s1_count == window_count:
            return True

        # Slide the window to check all the char apart from the initial window.
        for left in range(len(s2) - window_size):
            #Remove outgoing char
            outgoing = s2[left] 
            window_count[outgoing] -= 1

            # check freq of that char, if 0 delete from dict
            if window_count[outgoing] == 0:
                del window_count[outgoing]
            
            # add incoming char
            incoming = s2[left + window_size]
            window_count[incoming] = window_count.get(incoming, 0) + 1

            # Compare the freq maps for both dict
            if s1_count == window_count:
                return True

        return False


            
        