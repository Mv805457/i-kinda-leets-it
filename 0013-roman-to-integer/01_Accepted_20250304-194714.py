class Solution:
    def romanToInt(self, s: str) -> int:
        z = 0
        y = 0
        for i in range(len(s)):
            try:
                if s[i] == "M":
                    if i > 0 and s[i - 1] == "C":
                        z += 900 - 100
                    else:
                        z += 1000
                elif s[i] == "D":
                    if i > 0 and s[i - 1] == "C":
                        z += 400 - 100
                    else:
                        z += 500
                elif s[i] == "C":
                    if i > 0 and s[i - 1] == "X":
                        z += 90 - 10
                    else:
                        z += 100
                elif s[i] == "L":
                    if i > 0 and s[i - 1] == "X":
                        z += 40 - 10
                    else:
                        z += 50
                elif s[i] == "X":
                    if i > 0 and s[i - 1] == "I":
                        z += 9 - 1
                    else:
                        z += 10
                elif s[i] == "V":
                    if i > 0 and s[i - 1] == "I":
                        z += 4 - 1
                    else:
                        z += 5
                elif s[i] == "I":
                    z += 1
            except:
                y = 1
        return z
