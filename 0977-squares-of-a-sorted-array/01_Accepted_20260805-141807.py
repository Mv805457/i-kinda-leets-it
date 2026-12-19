class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        t=[]
        for i in nums:
            t.append(abs(i))
        k=[0]*(max(t)+1)
        for i in t:
            k[i]+=1
        s=[]
        for i in range(len(k)):
            if(k[i]>0):
                while(k[i]!=0):
                    s.append(i**2)
                    k[i]-=1
        return s
        

