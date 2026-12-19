class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        c=0
        d=list(allowed)
        d.sort()
        for i in words:
            e=list(i)
            e.sort()
            f=set(d)
            g=set(e)
            if g | f == f:
                c+=1 
        print(d)
        return c

