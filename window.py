from collections import deque
from math import isfinite


class Window:
    def __init__(self):
        self.values = deque(maxlen=5)

    def read(self, value):
        self.values.append(value)
        if len(self.values) == 5:
            return round(sum(self.values) / 5, 2)
