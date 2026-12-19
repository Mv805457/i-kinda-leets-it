class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        e=0
        o=0
        c=0
        if(len(nums)>1):
            for i in nums:
                if(c%2==0):
                    e+=i
                else:
                    o+=i
                c+=1
            return e-o
        else:
            return nums[0]


            