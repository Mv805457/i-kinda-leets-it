class Solution:
    def countWords(self, words1: List[str], words2: List[str]) -> int:
        l=dict()
        for i in words1:
            if(i not in l):
                l[i]=1
            else:
                l[i]+=1
        t=[]
        j=[]
        for i in l:
            if(l[i]==1):
                t.append(i)
        for i in words2:
            if(i not in l):
                l[i]=1
            else:
                l[i]+=1
        for i in t:
            if(l[i]==2):
                j.append(i)
        return len(j)
            

        