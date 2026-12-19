class Solution:
    def largestGoodInteger(self, num: str) -> str:
        s=[]
        for i in range(1,len(num)-1):
            if(num[i-1]==num[i] and num[i]==num[i+1]):
                s.append(num[i-1]+num[i]+num[i+1])
        if(len(s)>0):
            return max(s)
        else:
            return ""
