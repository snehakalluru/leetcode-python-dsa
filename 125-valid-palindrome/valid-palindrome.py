class Solution:
    def isPalindrome(self, s: str) -> bool:
        value = "".join(c.lower() for c in s if c.isalnum())
        return value == value[::-1]
        