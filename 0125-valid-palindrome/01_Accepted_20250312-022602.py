class Solution:
    def isPalindrome(self, s: str) -> bool:
        k = []
        for char in s:
            if char.isalnum():
                k.append(char.lower())
        g=k[::-1]
        if(g==k):
            return( True)
        else:
            return( False)
