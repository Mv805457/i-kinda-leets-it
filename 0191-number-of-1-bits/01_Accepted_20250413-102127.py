class Solution:
    def hammingWeight(self, n: int) -> int:
            m=0
            if n == 0:
                return "0"
            binary = ""
            while n > 0:
                binary = str(n % 2) + binary
                n = n // 2
            for i in binary:
                if i=="1":
                    m+=1
            return m

