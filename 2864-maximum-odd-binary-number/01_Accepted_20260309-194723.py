class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        z,o=0,0
        f=""
        for i in s:
            if(i=="0"):
                z+=1
            else:
                o+=1
        if(o==1):
            f="0"*z+"1"
        else:
            f="1"*(o-1)+"0"*z+"1"
        return f
            


