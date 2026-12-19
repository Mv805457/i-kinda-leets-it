class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        if len(nums)==1:
            if(nums[0]==0):
                return 1
            elif(nums[0]==1):
                return 2
            else:
                return 1
        newn=[]
        for i in nums:
            if(i>0 and i<2147483645):
                newn.append(i)
        if(len(newn)==0 ):
            return 1
        if(min(newn)>1):
            return 1
        l=[0]*(max(newn)+1)
        for i in newn:
            l[i]+=1
        for i in range(len(l)):
            if(l[i]==0 and i!=0):
                return i
        return max(newn)+1

            
        
        