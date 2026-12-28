class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        value = {}
        for index, num in enumerate(numbers):
            diff = target - num
            if diff not in value:
                value[num] = index
            else:
                return [value[diff] + 1, index + 1]