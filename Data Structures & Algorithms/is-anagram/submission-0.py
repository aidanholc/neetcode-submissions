class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_tbl = dict()
        for c in s:
            if c in freq_tbl:
                freq_tbl[c] += 1
            else:
                freq_tbl[c] = 1
        
        for c in t:
            if c in freq_tbl:
                freq_tbl[c] -= 1
            else:
                return False
        return any(freq_tbl.values()) == 0