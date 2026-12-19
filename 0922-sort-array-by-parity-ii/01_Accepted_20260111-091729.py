class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        a,e,o=[],[],[]
        for i in range(len(nums)):
            if(nums[i]%2==0):
                e.append(nums[i])
            else:
                o.append(nums[i])
        i=0
        while(5):
            if(i==len(e)):
                break
            a.append(e[i])
            a.append(o[i])
            i+=1
        return a
            