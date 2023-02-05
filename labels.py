"""Normalize the limited drawing vocabulary used by this review."""
def canonical(labels):
    result = {}
    for raw in labels:
        key = ' '.join(raw.lower().split()).removesuffix(' eng drawing')
        key = key.replace('processingunit', 'processing unit')
        if key.endswith(' btm'):
            key = key[:-4] + ' bottom'
        if not key or key in result:
            raise ValueError('ambiguous component label')
        result[key] = raw
    return result
