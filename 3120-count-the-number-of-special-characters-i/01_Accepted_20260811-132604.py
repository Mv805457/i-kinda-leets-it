class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        a=65
        A=97
        s=0
        for i in range(26):
            if(chr(a) in word and chr(A) in word):
                s+=1
            a+=1
            A+=1
        return s