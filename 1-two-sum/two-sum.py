class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        value = {}
        for index, num in enumerate(nums):
            diff = target - num
            if diff in value:
                return [value[diff], index]
            value[num] = index


        