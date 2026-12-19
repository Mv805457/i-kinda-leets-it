class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        a = ["".join(sorted(i)) for i in strs]
        k=[]
        visited=set()
        for i in range(len(a)):
            if i in visited:
                continue
            group=[strs[i]]
            visited.add(i)
            for j in range(i+1,len(a)):
                if a[i]==a[j]:
                    group.append(strs[j])
                    visited.add(j)
            k.append(group)
        return k
        