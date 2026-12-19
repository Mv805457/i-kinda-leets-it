import random
import math
class Solution:
    def __init__(self, radius: float, x_center: float, y_center: float):
        self.R = radius
        self.cx = x_center
        self.cy = y_center
    def randPoint(self) -> List[float]:
        t = random.uniform(0,2*3.1415)
        r = self.R*(random.random()**0.5)
        x = self.cx+r*math.cos(t)
        y = self.cy+r*math.sin(t)
        return [x, y]