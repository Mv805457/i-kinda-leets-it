class Solution:
    def alternateDigitSum(self, n: int) -> int:
        s,m=0,2
        for i in str(n):
            s+=(int(i)*(-1)**(m%2))
            m+=1
        return s


