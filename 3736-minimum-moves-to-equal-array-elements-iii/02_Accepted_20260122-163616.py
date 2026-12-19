class Solution:
    def minMoves(self, nums: List[int]) -> int:
        a=max(nums)
        i,c=0,0
        while(i!=len(nums)):
            if(nums[i]==a):
                i+=1
            else:
                c+=a-nums[i]
                i+=1
        return c