class Solution:
    def calculate(self, s: str) -> int:
        s=s.strip()
        t=list(s)
        b=[]
        q=""
        for i in t:
            if i!=" ":
                q+=i
        a=[]
        num=""
        for i in q:
            if i.isdigit():
                num+=i
            else:
                a.append(int(num))
                b.append(i)
                num=""
        a.append(int(num))
        
        i=0
        while i<len(b):
            if b[i]=="*" or b[i]=="/":
                if b[i]=="*":
                    a[i]=a[i]*a[i+1]
                else:
                    a[i]=int(a[i]/a[i+1])
                a.pop(i+1)
                b.pop(i)
            else:
                i+=1
        
        ans=a[0]
        for i in range(len(b)):
            if b[i]=="+":
                ans+=a[i+1]
            else:
                ans-=a[i+1]
        
        return ans