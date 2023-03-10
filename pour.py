from window import Window


class Pour:
    def __init__(self):
        self.window = Window()

    def command(self, sample, tilt=False):
        if self.window.read(sample) is None:
            return ()
        if tilt:
            return ('forward',)
        return ('stop',)
