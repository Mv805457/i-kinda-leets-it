class Solution:
    def reverseWords(self, s: str) -> str:
        t=s.split()
        w=""
        for i in t:
            w+=i[::-1]+" "
        return w[:len(w)-1:]