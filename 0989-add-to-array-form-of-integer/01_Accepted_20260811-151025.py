class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        l = list(str(k))
        num = num[-1::-1]
        l = l[-1::-1]
        while len(num) < len(l):
            num.append(0)
        for i in range(len(l)):
            num[i] += int(l[i])
        for i in range(len(num)):
            if num[i] >= 10:
                if i < len(num) - 1:
                    num[i + 1] += num[i] // 10
                else:
                    num.append(num[i] // 10)
                num[i] %= 10
        return num[-1::-1]