import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = max(piles)
        max_k = k
        min_k = 0
        mid_point = -1
        not_small =  self.check_k(piles, k, h)
        not_big =  not self.check_k(piles, k - 1, h)
        i = 0
        while not (not_small and not_big):
            if k == 1:
                return k
            if not not_big: # If we're too big, check a smaller k
                max_k = k
                mid_point = (max_k - min_k) / 2

                k = math.ceil(k - mid_point)
                not_small =  self.check_k(piles, k, h)
                not_big =  not self.check_k(piles, k - 1, h)
            else: # If we're too small, check a bigger k
                min_k = k
                mid_point = (max_k - min_k) / 2

                k = math.ceil(k + mid_point)
                not_small =  self.check_k(piles, k, h)
                not_big =  not self.check_k(piles, k - 1, h)
        return k


    def check_k(self, piles, k, h):
        k = 1 if k == 0 else k
        time_taken = sum([math.ceil(x / k) for x in piles])
        return time_taken <= h