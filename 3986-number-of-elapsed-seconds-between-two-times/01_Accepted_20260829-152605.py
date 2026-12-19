class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        l=startTime.split(":")
        t=endTime.split(":")
        i=0
        s=0
        for i in range(len(l)):
            if i==0:
                s+=(int(l[i])-int(t[i]))*60*60
            elif i==1:
                s+=(int(l[i])-int(t[i]))*60
            else:
                s+=(int(l[i])-int(t[i]))
        return abs(s)