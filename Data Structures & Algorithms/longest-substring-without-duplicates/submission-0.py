class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0 
        window_left = -1
        window_right = 0
        letter_set = set()

        cur_len = 0
        while window_right < len(s):
            if s[window_right] not in letter_set:
                letter_set.add(s[window_right])
                cur_len += 1
                if cur_len > max_len:
                    max_len = cur_len
            else:
                while s[window_right] in letter_set:
                    window_left += 1
                    letter_set.remove(s[window_left])
                    cur_len -=  1 #could be more efficient and just do diff between right and left at the end, but this is more intuitive
                letter_set.add(s[window_right])
                cur_len += 1
            window_right += 1
        return max_len
                

