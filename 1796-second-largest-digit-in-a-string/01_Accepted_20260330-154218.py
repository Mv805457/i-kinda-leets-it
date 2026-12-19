class Solution:
    def secondHighest(self, s: str) -> int:
        maz=0
        a=set()
        for i in s:
            if i in "0123456789":
                d=int(i)
                a.add(i)
                if(d>maz):
                    maz=d
        if(len(a)>1):
            l=list(a)
            l.sort()
            return int(l[-2])
        else:
            return -1