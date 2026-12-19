class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        b=1
        l=len(nums)-2
        if(len(nums)==1):
            return 0
        if(len(nums)==2):
            if(nums[1]>nums[0]):
                return 1
            return 0
        if(len(nums)>2):
            while(True):
                if(nums[b]>nums[b-1] and nums[b]>nums[b+1]):
                    return b
                if(nums[l]>nums[l-1] and nums[l]>nums[l+1]):
                    return l
                b+=1
                l-=1
                if(b>=l):
                    return nums.index(max(nums))
