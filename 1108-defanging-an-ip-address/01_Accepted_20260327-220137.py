class Solution:
    def defangIPaddr(self, add: str) -> str:
        s=""
        for i in add:
            if i!=".":
                s+=i
            else:
                s+="[.]"
        return s