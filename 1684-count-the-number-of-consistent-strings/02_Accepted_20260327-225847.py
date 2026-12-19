class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        c=0
        d=list(allowed)
        d.sort()
        f=set(d)
        for i in words:
            e=list(i)
            e.sort()
            g=set(e)
            if g | f == f:
                c+=1 
        return c

