class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        l = []
        for c in s:
            if c.isalpha():
                l.append(c)
        res = ""
        for c in s:
            if c.isalpha():
                res += l.pop()
            else:
                res += c
        return res
