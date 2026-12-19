class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        e,o=0,0
        for i in nums:
            if i%2==0:
                e=e+1
            else:
                o=o+1
        arr=[0]*e+[1]*o
        return arr