"""Locate the first different command or unequal trace length."""
from itertools import zip_longest
from demo import trace, json, Path


def first(left, right):
    for i, (a, b) in enumerate(zip_longest(left, right), 1):
        if a != b:
            return i, a, b


if __name__ == '__main__':
    normal, limit = (json.loads(Path('examples', k+'.json').read_text())
                     for k in ('cycle', 'limit'))
    print(first(trace(normal), trace(limit)))
