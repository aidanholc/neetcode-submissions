class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        n_list = [1] * n
        for i in range(m-1):
            for j in range(n):
                if j == 0:
                    prev_val = 1
                    continue # left side of grid always only has 1 way to get there, just go straight down
                n_list[j] = n_list[j] + n_list[j-1]
        return n_list[-1]