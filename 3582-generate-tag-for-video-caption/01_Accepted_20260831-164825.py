class Solution:
    def generateTag(self, caption: str) -> str:
        l = caption.split()
        s = "#"
        for i in range(len(l)):
            if i == 0:
                s += l[i].lower()
            else:
                s += l[i][0].upper() + l[i][1:].lower()
            if len(s) >= 100:
                s = s[:100]
                break
        return s