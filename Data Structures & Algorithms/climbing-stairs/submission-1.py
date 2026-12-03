class Solution:
    def climbStairs(self, n: int) -> int:
        cache = [-1] * (n + 2)
        cache[n] = 1
        cache[n+1] = 0
        for i in range(n - 1, -1, -1):
            if cache[i] == -1: # Build onto the cache if neccesary
                cache[i] = cache[i+1] + cache[i+2]
        return cache[0]