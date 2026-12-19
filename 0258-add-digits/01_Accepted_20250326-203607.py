class Solution:
    def addDigits(self, num: int) -> int:
        s=0
        while(True):
            s+=num%10
            num=num//10
            if(num==0):
                if(s%10==s):
                    return s
                else:
                    num=s
                    s=0

