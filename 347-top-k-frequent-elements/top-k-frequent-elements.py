class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        value = {}
        for num in nums:
            if num in value:
                value[num] += 1
            else:
                value[num] = 1
        groups = []
        for num, count in value.items():
            groups.append([count, num])
        groups.sort(reverse=True)
        
        return [groups[i][1] for i in range(k)]

