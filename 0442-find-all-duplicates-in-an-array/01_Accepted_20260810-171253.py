class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        l=[0]*(max(nums)+1)
        t=[]
        for i in nums:
            l[i]+=1
        for i in range(len(l)):
            if(l[i]==2):
                t.append(i)
        return t