class Solution:
    def maximumValue(self, strs: List[str]) -> int:
        l=[]
        for i in strs:
            try:
                s=int(i)
                l.append(s)
            except:
                s=len(i)
                l.append(len(i))
        return max(l)