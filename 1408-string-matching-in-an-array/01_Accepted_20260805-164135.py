class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        l=[]
        c=0
        for i in words:
            c=0
            for j in words:
                if(i in j):
                    c+=1
            if(c>1):
                l.append(i)
        return l