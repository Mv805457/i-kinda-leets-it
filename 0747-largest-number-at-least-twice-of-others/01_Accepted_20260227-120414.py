class Solution:
    def dominantIndex(self, nums: List[int]) -> int:
        a=max(nums)
        s=0
        pos=0
        b=False
        for i in nums:
            if (i != a and b==False):
                pos+=1
            if(i==a):
                b=True
            if a>=2*i:
                s+=1
        if(s==len(nums)-1):
            return pos
        else:
            return -1
