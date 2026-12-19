class Solution:
    def maxFreqSum(self, s: str) -> int:
        a=[0]*27
        for i in s:
            a[ord(i)-97]+=1
        b=max(a[0],a[4],a[8],a[14],a[20])
        c=max(max(a[1:4]),max(a[5:8]),max(a[9:14]),max(a[15:20]),max(a[21:27]))
        return b+c