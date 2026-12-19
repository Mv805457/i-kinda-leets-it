class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        w=""
        v=""
        for i in word1:
            w+=i
        for i in word2:
            v+=i
        return v==w