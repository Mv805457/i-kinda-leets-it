class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            if(nums[i]<0):
                nums[i]*=-1
        nums.sort()
        s=0
        n=len(nums)
        for i in range(n//2,n):
            s+=nums[i]**2
        for i in range(n//2):
            s-=nums[i]**2
        print(nums)
        return s