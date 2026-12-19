class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()
        if(nums[0]>=0 or nums[-1]<0 or len(nums)==3):
            return nums[-1]*nums[-2]*nums[-3]
        else:
            if nums[-1]*nums[-2]*nums[-3] > nums[0]*nums[1]*nums[-1] :
                return nums[-1]*nums[-2]*nums[-3]
            else:
                return nums[0]*nums[1]*nums[-1]
