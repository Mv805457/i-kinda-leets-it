class Solution:
    def sqsum(self,n):
        s=[i*i for i in n]
        st=sum(s)
        if st==1 or st==7:
            return True
        elif st<10:
            return False
        else:
            return self.sqsum([int(char) for char in str(st)])

    def isHappy(self, n: int) -> bool:
        digits = [int(char) for char in str(n)]
        return self.sqsum(digits)
