class Solution:
    def constructRectangle(self, area: int) -> List[int]:
        a=[]
        b=[]
        c={}
        if area==1:
            return [1,1]
        for i in range(1,area//2+1):
            if (area%i==0):
                if(i>=area//i):
                    a.append([i,area//i])
                else:
                    a.append([area//i,i])
        for i in range(len(a)):
            b.append(a[i][0]-a[i][1])
            c[str(i)]=b[i]
        a_list = [key for key, value in c.items() if value == min(b)]
        return a[int(a_list[0])]
