class Solution:
    def isPossibleToSplit(self, nums: List[int]) -> bool:
        d=dict()
        t=set()
        for i in nums:
            if i not in t:
                d[str(i)]=1
                t.add(i)
            else:
                d[str(i)]+=1
        io=0
        it=0
        ith=0
        for i in d:
            if(d[i]==1):
                io+=1
            elif(d[i]==2):
                it+=1
            else:
                ith+=1
        if(ith>0):
            return False
        return True
        
        

