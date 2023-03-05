from window import Window


class Extension:
    def __init__(self):
        self.window = Window()
        self.angle = -90

    def request(self, sample):
        mean = self.window.read(sample)
        if mean is not None and mean > 100:
            return 'tilt enabled'
        self.angle += 5
        if self.angle > 90:
            return f'limit exceeded {self.angle}'
        return f'angle {self.angle}'
