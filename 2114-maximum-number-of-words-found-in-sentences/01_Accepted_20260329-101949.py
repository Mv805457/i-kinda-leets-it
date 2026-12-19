class Solution:
    def mostWordsFound(self, sent: List[str]) -> int:
        l=[]
        for i in sent:
            j=i.split(" ")
            l.append(len(j))
        return max(l)