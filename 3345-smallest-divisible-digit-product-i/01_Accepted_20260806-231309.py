class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        def a(m):
            s=str(m)
            p=1
            for i in s:
                p*=int(i)
            return p
        while(True):
            if(a(n)%t==0):
                return n
            else:
                n+=1
            
            
            