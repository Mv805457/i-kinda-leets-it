class Solution:
    def isPalindrome(self, x: int) -> bool:
        s=str(x);
        j=""
        for i in range(len(s)-1,-1,-1):
            j=j+s[i]
            
        if(s==j):
            return True
        else:
            return False

        