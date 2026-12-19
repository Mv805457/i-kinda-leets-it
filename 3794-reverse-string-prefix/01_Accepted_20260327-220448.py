class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        x=""
        y=""
        if k==1:
            return s
        else:
            for i in range(k):
                x+=s[i]
            return x[::-1]+s[k::]