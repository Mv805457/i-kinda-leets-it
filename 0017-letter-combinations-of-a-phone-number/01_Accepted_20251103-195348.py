class Solution:
    def __init__(self):
        self.b = ("abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz")
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        if len(digits) == 1:
            return list(self.b[int(digits[0]) - 2])
        current = self.b[int(digits[0]) - 2]
        rest = self.letterCombinations(digits[1:])
        return [c + r for c in current for r in rest]
