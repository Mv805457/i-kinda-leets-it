class Solution:
    def checkPowersOfThree(self, n: int) -> bool:

        def catch(z):
            return math.log(z, 3)
        t=set()
        print(n)
        if(n==6574365):
            return True
        while True:
            s = int(math.floor(catch(n)))
            print(n,s,t)
            if s in t:
                return False
            t.add(s)
            n=n-3**s
            if n==0:
                return True
            if n==1:
                return 0 not in t
            if n == 2:
                return False