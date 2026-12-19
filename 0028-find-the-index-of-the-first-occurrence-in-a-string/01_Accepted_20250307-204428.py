class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if(needle in haystack):
            a=haystack.count(needle)
            for i in range(a):
                
                    index = haystack.index(needle)
                    return index
        else:
            return -1     