from collections import deque
from math import isfinite


class Window:
    def __init__(self):
        self.values = deque(maxlen=5)

    def read(self, value):
        if type(value) not in (int, float) or not isfinite(value):
            raise ValueError('expected a finite sensor reading')
        self.values.append(value)
        if len(self.values) == 5:
            return round(sum(self.values) / 5, 2)
