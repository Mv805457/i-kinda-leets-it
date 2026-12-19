class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        n=len(arr)
        h,l=n-1,0
        while(h>=l):
            mid=(h+l)//2
            if(arr[mid]>arr[mid+1] and arr[mid]>arr[mid-1]):
                return mid
            if(arr[mid]<arr[mid+1]):
                l=mid+1
            else:
                h=mid-1
        return l