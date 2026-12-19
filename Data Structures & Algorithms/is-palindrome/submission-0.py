import math
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(c.lower() for c in s if c.isalnum())
        mid = len(s) / 2
        return s[:math.ceil(mid)] == s[math.floor(mid):][::-1]