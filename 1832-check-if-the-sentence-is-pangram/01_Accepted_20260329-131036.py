class Solution:
    def checkIfPangram(self, s: str) -> bool:
        if(len(s)<26):
            return False
        d=set(s)
        return len(d)==26
        