class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        z=0
        a=False
        for i in word:
            if(i==ch):
                a=True
                break
            else:
                z+=1
        if(a==False):
            return word
        else:
            y=word[:z+1:]
            print(y,y[-1::-1]+word[z+1::],y[-1::-1],word[z+1::])
            return y[-1::-1]+word[z+1::]