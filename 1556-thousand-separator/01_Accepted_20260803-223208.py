class Solution:
    def thousandSeparator(self, n: int) -> str:
        if(n<1000):
            return str(n)
        s=str(n) # 123891383
                 # 012345678
        t=0
        k=""
        for i in range(len(s)-1,-1,-1):
            if(t%3==0 and t!=0):
                k="."+k
            k=s[i]+k
            t+=1
            print(k)
        return k
