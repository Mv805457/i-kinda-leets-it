class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        s=0
        l=len(pref)
        for i in words:
            if i[0:l]==pref:
                s+=1
            print(i[0:l+1])
        return s