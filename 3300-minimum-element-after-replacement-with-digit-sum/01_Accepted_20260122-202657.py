class Solution:
    def minElement(self, nums: List[int]) -> int:
        m=nums[-1]
        for i in range(len(nums)):
            s=0
            a=list(str(nums[i]))
            for j in a:
                s+=int(j)
            nums[i]=s
            if s<m:
                m=s
        return m

