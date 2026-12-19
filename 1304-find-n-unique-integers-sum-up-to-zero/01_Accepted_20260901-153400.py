class Solution:
    def sumZero(self, n: int) -> List[int]:
        l=[]
        if(n==1):
            return [0]
        if(n%2==0):
            j=1
            for i in range(n//2):
                l.append(j)
                l.append(-1*j)
                j+=1
        else:
            l.append(0)
            n-=1
            j=1
            for i in range(n//2):
                l.append(j)
                l.append(-1*j)
                j+=1
        return l
