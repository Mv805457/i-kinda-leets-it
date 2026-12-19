class Solution:
    def checkDivisibility(self, n: int) -> bool:
        a=sum(int(d) for d in str(n))
        p=1
        for d in str(n):
            p*=int(d)
        if(n%(a+p)==0):
            return True
        return False