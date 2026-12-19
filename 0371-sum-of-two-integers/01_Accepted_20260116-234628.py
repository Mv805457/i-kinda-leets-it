class Solution:
    def getSum(self, a: int, b: int) -> int:
        if(b==0):
            return a
        else:
            m=[a,b]
            return sum(m)