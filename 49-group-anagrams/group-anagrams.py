class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for word in strs:
            count = {}
            for x in word:
                if x not in count:
                    count[x] = 1
                else:
                    count[x] += 1
            key = tuple(sorted(count.items()))
            if key not in groups:
                groups[key] = [word]
            else:
                groups[key].append(word)
        return list(groups.values())
            
        