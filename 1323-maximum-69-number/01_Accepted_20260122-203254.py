class Solution:
    def maximum69Number (self, num: int) -> int:
        s=""
        a=False
        if "6" in str(num):
            for i in str(num):
                if(i=="6" and a==False):
                    s+="9"
                    a=True
                    continue
                s+=i
        else:
            return num
        return int(s)
