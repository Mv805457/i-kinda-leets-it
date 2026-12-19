class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        A=s1.split(" ")
        B=s2.split(" ")
        a=set()
        b=set()
        no=set()
        for i in A:
            if(i not in a):
                a.add(i)
            else:
                no.add(i)
        for i in B:
            if(i not in b):
                b.add(i)
            else:
                no.add(i)
        c=a.symmetric_difference(b)
        c=c.difference(no)
        return list(c)