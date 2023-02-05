"""Compare normalized labels. No CAD reader or file resolution."""
import json
from pathlib import Path


def gaps(labels):
    assembly, parts, drawings = (set(labels[k]) for k in ('embedded', 'parts', 'drawings'))
    return {'unmatched references': sorted(assembly - parts),
            'parts outside matches': sorted(parts - assembly),
            'drawings without parts': sorted(drawings - parts),
            'parts without drawings': sorted(parts - drawings)}


if __name__ == '__main__':
    print(gaps(json.loads(Path('examples/parts.json').read_text())))
