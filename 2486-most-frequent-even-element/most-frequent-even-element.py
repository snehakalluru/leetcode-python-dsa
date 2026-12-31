class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        value = {}
        for num in nums:
            if num % 2 == 0:
                if num in value:
                    value[num] += 1
                else:
                    value[num] = 1
        if not value:
            return -1
        
            
        return min(value, key=lambda x: (-value[x], x))