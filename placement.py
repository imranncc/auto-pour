from window import Window


class Placement:
    def __init__(self):
        self.window = Window()
        self.streak = 0

    def observe(self, sample):
        mean = self.window.read(sample)
        if mean is None:
            return 'dark'
        if mean > 65:
            self.streak = 0
            return 'red'
        self.streak += 1
        return 'green'

    @property
    def ready(self):
        return self.streak >= 5
