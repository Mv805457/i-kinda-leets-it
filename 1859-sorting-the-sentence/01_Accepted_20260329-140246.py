class Solution:
    def sortSentence(self, s: str) -> str:
        t=s.split(" ")
        j=[""]*(len(t)+2)
        for i in t:
            ind=int(i[-1])
            j[ind-1]=i[:len(i)-1:]
        s=""
        for i in j:
            s+=i+" "
        return s[:len(s)-3:]