class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        value = {}
        for n, num in enumerate(nums):
            diff = target - num
            if diff in value:
                return [value[diff], n]
            value[num] = n


        