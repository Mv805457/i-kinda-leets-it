class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        c=0
        l=[]
        for i in range(len(nums)-2):
            if(nums[i]+nums[i+1]==nums[i+2]):
                c+=1
            else:
                c=0
            l.append(c)
            print (c)
        print(l)
        return max(l)+2
