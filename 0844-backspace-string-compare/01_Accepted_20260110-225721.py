class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(t):
            s = []
            for ch in t:
                if ch == "#":
                    if s:
                        s.pop()
                else:
                    s.append(ch)
            return s
        return build(s) == build(t)
