class Solution:
    def isValid(self, strs: str) -> bool:
        while "()" in strs or "[]" in strs or "{}" in strs:
            strs = strs.replace("()", "").replace("[]", "").replace("{}", "")
        return strs == ""
