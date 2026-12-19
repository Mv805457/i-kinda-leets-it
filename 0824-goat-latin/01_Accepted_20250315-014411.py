class Solution:
    def toGoatLatin(self, st: str) -> str:
        s = st.split(" ")
        result = []
        for i in range(len(s)):
            if s[i][0] in 'AEIOUaeiou':
                m = s[i] + "ma"
            else:
                m = s[i][1:] + s[i][0] + "ma"
            m += "a" * (i + 1)
            result.append(m)
        return(" ".join(result))
              