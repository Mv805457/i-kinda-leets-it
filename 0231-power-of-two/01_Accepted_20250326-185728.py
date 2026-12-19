class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        a=0
        if(n==0):
            return False
        while(a==0):
            if(n==1):
                return True
            elif(n%2==0):
                n=n/2
            elif(n%2==1):
                return False