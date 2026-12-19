class Solution:
    def searchRange(self, a: List[int], target: int) -> List[int]:
        l = 0
        h = len(a) - 1
        mid = -1
        while l <= h:
            mid = (l + h) // 2
            if a[mid] == target:
                break
            elif a[mid] > target:
                h = mid - 1
            else:
                l = mid + 1
        if mid == -1 or a[mid] != target: 
            return [-1, -1]

        k = mid
        n = [mid] 
        while k > 0 and a[k-1] == a[mid]:
            k -= 1
        n[0] = k 

        k = mid
        while k < len(a)-1 and a[k+1] == a[mid]: 
            k += 1
        n.append(k) 

        return n
