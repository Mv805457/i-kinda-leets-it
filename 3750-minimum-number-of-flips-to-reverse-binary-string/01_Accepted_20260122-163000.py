class Solution:
    def minimumFlips(self, n: int) -> int:
        bin1=str(bin(n))[2::]
        bin2=str(bin1)[::-1]
        c=0
        for i in range(len(bin1)):
            if(bin1[i]!=bin2[i]):
                c+=1
        return c