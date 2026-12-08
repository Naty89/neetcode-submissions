class Solution:
    def isPalindrome(self, s: str) -> bool:
        result = "".join(c for c in s if c.isalnum()).lower()

        half = len(result)//2

        right = ''
        for i in range(half):
            right += result[i]
    
        left = ''
        for i in range(len(result)-1, len(result)-half-1, -1):
            left += result[i]

        return left == right
