class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        num=0
        for i in range(1,max(a,b)+1):
            if (a%i==0 and b%i==0):
                num+=1
        return num