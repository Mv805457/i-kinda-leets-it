class Solution:
    def wordPattern(self, p: str, s: str) -> bool:
        words = s.split()
        if len(p) != len(words):
            return False
        c = {}
        w = {}
        for char, word in zip(p, words):
            if char in c:
                if c[char] != word:
                    return False
            else:
                c[char] = word
            if word in w:
                if w[word] != char:
                    return False
            else:
                w[word] = char
        return True
