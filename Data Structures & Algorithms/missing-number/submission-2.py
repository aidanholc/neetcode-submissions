class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        num_set = set(nums)
        for i in range(len(num_set)):
            if i not in num_set:
                return i
        return len(num_set)