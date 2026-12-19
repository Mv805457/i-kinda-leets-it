class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        j=0
        k=[]
        for i in nums:
            count = nums.count(i)
            if count==1:
                k.append(i)
        return k
