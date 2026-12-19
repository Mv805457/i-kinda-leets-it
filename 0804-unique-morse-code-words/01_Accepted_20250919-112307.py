class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        a=set()
        b=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]

        for i in words:
            l=""
            for j in i:
                l=l+b[ord(j)-97]
            if(l not in a):
                a.add(l)
        return len(a)