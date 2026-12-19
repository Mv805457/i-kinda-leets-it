class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        sys.set_int_max_str_digits(10000)
        n1=0
        n2=0
        for i in num1:
            if(i=="1"):
                n1=n1*10+1
            if(i=="2"):
                n1=n1*10+2
            if(i=="3"):
                n1=n1*10+3
            if(i=="4"):
                n1=n1*10+4
            if(i=="5"):
                n1=n1*10+5
            if(i=="6"):
                n1=n1*10+6
            if(i=="7"):
                n1=n1*10+7
            if(i=="8"):
                n1=n1*10+8
            if(i=="9"):
                n1=n1*10+9
            if(i=="0"):
                n1=n1*10+0
        for i in num2:
            if(i=="1"):
                n2=n2*10+1
            if(i=="2"):
                n2=n2*10+2
            if(i=="3"):
                n2=n2*10+3
            if(i=="4"):
                n2=n2*10+4
            if(i=="5"):
                n2=n2*10+5
            if(i=="6"):
                n2=n2*10+6
            if(i=="7"):
                n2=n2*10+7
            if(i=="8"):
                n2=n2*10+8
            if(i=="9"):
                n2=n2*10+9
            if(i=="0"):
                n2=n2*10+0
        return(str(n1+n2))