class Solution:
    def reverseString(self, s: List[str]) -> None:
        a=""
        for i in range(len(s)//2):
            a=s[i]
            s[i]=s[len(s)-1-i]
            s[len(s)-1-i]=a
        