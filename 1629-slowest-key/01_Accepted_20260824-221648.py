class Solution:
    def slowestKey(self, r: List[int], ke: str) -> str:
        k=0
        a=False
        l=[0]*(len(r)+1)
        for i in range(len(r)):
            if a==False:
                a=True
                continue
            l[i]=r[i]-r[k]
            k+=1
        l[0]=r[0]
        l=l[0:len(r):1]
        a=max(l)
        t=[]
        for i in range(len(l)):
            if l[i]==a:
                t.append(ke[i])
        return max(t)
        
        
            