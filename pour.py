from window import Window


class Pour:
    def __init__(self):
        self.window = Window()

    def command(self, sample, tilt=False, reset=False):
        if self.window.read(sample) is None:
            return ()
        if tilt:
            return ('forward',)
        if reset:
            return ('reverse', 'angle 90', 'wait 12 s', 'return')
        return ('stop',)
