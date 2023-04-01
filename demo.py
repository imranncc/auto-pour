import json
from pathlib import Path
from replay import Replay


def trace(rows):
    replay = Replay()
    n = 0
    for count, inputs in rows:
        for _ in range(count):
            n += 1
            before = replay.phase
            output = replay.poll(**inputs)
            yield f"{n:02} {before} -> {replay.phase} | {', '.join(output) or '-'}"


if __name__ == '__main__':
    for line in trace(json.loads(Path('examples/cycle.json').read_text())):
        print(line)
