class Solution:
    def equalFrequency(self, word: str) -> bool:
        d={}
        t=set()
        for i in word:
            if i not in t:
                d[i]=1
                t.add(i)
            else:
                d[i]+=1
        q={}
        for i in d:
            if d[i] not in q:
                q[d[i]]=1
            else:
                q[d[i]]+=1
        if len(q)>2:
            return False
        if len(q)==1:
            f=list(q.keys())[0]
            return f==1 or q[f]==1
        a=list(q.keys())
        x,y=a[0],a[1]
        if x==1 and q[x]==1:
            return True
        if y==1 and q[y]==1:
            return True
        if abs(x-y)==1:
            if x>y and q[x]==1:
                return True
            if y>x and q[y]==1:
                return True
        return False