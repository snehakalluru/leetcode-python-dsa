class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:

        jewel_sets = set(jewels)
        count = 0
        for letter in stones:
            if letter in jewel_sets:
                count += 1
        return count
       

       