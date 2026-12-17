class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_table = dict()
        for i, val in enumerate(nums):
            complement = target - val
            if complement in seen_table.keys():
                return [seen_table[complement], i]
            seen_table[val] = i