class Solution:
    def maxArea(self, h: List[int]) -> int:
        left = 0
        right = len(h) - 1
        max_area = 0
        while left < right:
            width = right - left
            height = min(h[left], h[right])
            max_area = max(max_area, width * height)
            if h[left] < h[right]:
                left += 1
            else:
                right -= 1
        return(max_area)