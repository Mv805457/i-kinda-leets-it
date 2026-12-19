class Solution:
    def maxProduct(self, n: int) -> int:
        a=[]
        for i in str(n):
            a.append(int(i))
        a.sort()
        if(len(a)>=2):
            return a[-1]*a[-2]
        return 