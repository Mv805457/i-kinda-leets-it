class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        d=dict()
        l=[]
        for i in nums:
            d[i]=int(i,2)
            l.append(int(i,2))
        s=""
        for i in range(len(nums)):
            s+="1"
        t=int(s)
        tt=int(s,2)
        ttt=0
        for i in range(tt+1):
            if i not in l:
                ttt=i
                break
        t=bin(ttt)[2:]
        if len(t)==len(nums[0]):
            return t
        else:
            while(len(t)!=len(nums[0])):
                t="0"+t
            return t
        

