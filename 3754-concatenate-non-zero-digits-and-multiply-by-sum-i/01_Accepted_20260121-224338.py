class Solution:
    def sumAndMultiply(self, n: int) -> int:
        s=""
        sm=0
        if n<10:
            return n*n
        for i in str(n):
            if i!="0":
                s+=i
                sm+=int(i)
        return int(s)*sm