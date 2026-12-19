class Solution:
    def removeZeros(self, n: int) -> int:
        b=0
        if n<10:
            return n
        else:
            for i in str(n):
               if(i!="0"):
                   b=b*10+int(i)
            return b