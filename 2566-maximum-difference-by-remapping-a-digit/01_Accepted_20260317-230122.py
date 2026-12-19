class Solution:
    def minMaxDifference(self, num: int) -> int:
        ma=""
        mi=""
        j=0
        y=str(num)[0]
        z=min(list(str(num)))
        l,m=False,False
        for i in str(num):
            if(i!="9" and l==False):
                y=i
                l=True
            if(i!="0" and m==False):
                z=i
                m=True
            if(m==True and l==True):
                break
        for i in str(num):
            if i ==y and y!=z:
                ma+="9"
                mi+=i
            elif i == z and y!=z:
                ma+=i
                mi+="0"
            elif i==y and y==z:
                ma+="9"
                mi+="0"

            else:
                ma+=i
                mi+=i
        return int(ma)-int(mi)