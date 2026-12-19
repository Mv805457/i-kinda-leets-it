class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        a=[0]*(max(nums)+1)
        c=[]
        for i in nums:
            a[i]+=1
        for i in nums:
            b=a[0:i]
            c.append(sum(b))
        return c
