class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        d=dict()
        s=0
        for i in time:
            r=i%60
            if str(r) not in d:
                d[str(r)]=[i]
            else:
                d[str(r)].append(i)
        l=[]
        for i in d:
            x=(60-int(i))%60
            if str(x) in d and int(i)<=x:
                l.append((int(i),x))
        for i in l:
            t=i[0]
            tt=i[1]
            if t==tt:
                s+=len(d[str(t)])*(len(d[str(t)])-1)//2
            else:
                s+=len(d[str(t)])*len(d[str(tt)])
        return s