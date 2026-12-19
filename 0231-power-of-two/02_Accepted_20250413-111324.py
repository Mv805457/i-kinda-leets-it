class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        m=0
        if(n==0):
            return False
        if(n!=1):
            if(n%2==1):
                return False
        else:
            return True
        while(n>0):
            if(n%2==0):
                n=n//2
            elif(n==1):
                return True
            else:
                return False
        return False