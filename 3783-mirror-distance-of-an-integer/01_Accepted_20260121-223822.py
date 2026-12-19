class Solution:
    def mirrorDistance(self, n: int) -> int:
        a=list(str(n))
        a.reverse()
        b=0
        for i in a:
            b=b*10+int(i)
        return abs(n-b)