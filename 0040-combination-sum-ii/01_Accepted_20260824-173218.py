class Solution:

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        l=[0]*(target+1)

        for i in candidates:
            if(i<=target):
                l[i]+=1

        so=[]

        def solve(start, target, curr):
            if(target==0):
                so.append(curr[:])
                return

            for i in range(start,target+1):
                if(l[i]>0 and i<=target):
                    m=min(l[i],target//i)

                    for j in range(1,m+1):
                        curr.extend([i]*j)

                        solve(i+1,target-i*j,curr)

                        for k in range(j):
                            curr.pop()

        solve(1,target,[])

        return so