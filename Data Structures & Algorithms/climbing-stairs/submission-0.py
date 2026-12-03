class Solution:
    def climbStairs(self, n: int) -> int:
        cache = [-1] * (n + 2)
        cache[n] = 1
        cache[n+1] = 0
        for i in range(n - 1, -1, -1):
            self.build_cache(i, n, cache)
        return cache[0]


    def build_cache(self, i, n, cache):
        # Use Cache
        if cache[i] != -1:
            return cache[i]

        val = cache[i+1] + cache[i+2]
        cache[i] = val

