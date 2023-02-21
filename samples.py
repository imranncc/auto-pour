"""Partition a synthetic stream of sensor calls from the saved logging paths."""
def pairs(calls):
    it = iter(calls)
    for decision in it:
        try:
            logged = next(it)
        except StopIteration:
            raise ValueError('missing display read') from None
        yield decision, logged
