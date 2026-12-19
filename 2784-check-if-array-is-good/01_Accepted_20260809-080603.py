class Solution:
    def isGood(self, nums: List[int]) -> bool:
        if(len(nums)==1):
            return False
        if(len(nums)==2):
            if(nums[0]==1 and nums[1]==1):
                return True
            return False
        l=[0]*(max(nums)+1)
        for i in nums:
            l[i]+=1
        t=max(nums)
        o=False
        k=True
        for i in range(t):
            if(l[t]==2):
                o=True
            if(i!=t and l[i]!=1 and i!=0):
                k=False 
        return o & k
            

