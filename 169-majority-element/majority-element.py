class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        value = {}
        for num in nums:
            if num in value:
                value[num] += 1
            else:
                value[num] = 1
            if value[num] > len(nums) // 2:
                return num
