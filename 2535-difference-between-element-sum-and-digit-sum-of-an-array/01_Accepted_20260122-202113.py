class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        s1,s2=0,0
        for i in nums:
            s1+=(i)
            for j in str(i):
                s2+=int(j)
        return s1-s2
