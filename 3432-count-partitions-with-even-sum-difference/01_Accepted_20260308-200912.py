class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        i,j=0,0
        if(len(nums)==2):
            if((nums[0]-nums[1])%2==0):
                return 1
            return 0
        while i!=len(nums)-1:
            suba=nums[0:i+1]
            subb=nums[i+1::]
            if((sum(suba)-sum(subb))%2==0):   
                j+=1
            i+=1
        return j
