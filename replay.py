"""One synthetic poll at a time. Never connects to a device."""
from placement import Placement
from extension import Extension
from pour import Pour
from audit import reset_findings


class Replay:
    def __init__(self):
        self.phase = 'place'
        self.gate = Placement()
        self.lift = Extension()
        self.motor = Pour()

    def poll(self, sample=None, *, lift=False, tilt=False, reset=False):
        if self.phase in ('done', 'fault'):
            raise RuntimeError('start a new trace')
        if self.phase == 'place':
            light = self.gate.observe(sample)
            if self.gate.ready:
                self.phase = 'wait'
            return (light,)
        if self.phase == 'wait':
            if lift:
                self.phase = 'extend'
            return ()
        if self.phase == 'extend':
            result = self.lift.request(sample)
            if result == 'tilt enabled':
                self.phase = 'pour'
            elif result.startswith('limit'):
                self.phase = 'fault'
            return (result,)
        commands = self.motor.command(sample, tilt, reset)
        if 'return' in commands:
            self.phase = 'done'
        return (*commands, *reset_findings(commands, tilt, reset))
