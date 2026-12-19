class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        if((z-x)**2>(z-y)**2):
            return 2
        elif((z-x)**2<(z-y)**2):
            return 1
        return 0