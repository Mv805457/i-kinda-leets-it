class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        l=[0]*(max(nums)+1)
        for i in nums:
            if(i%2==0):
                l[i]+=1
        ma=max(l)
        if ma==0:
            return -1
        t=[]
        for i in range(len(l)):
            if l[i]==ma:
                t.append(i)
        return min(t)