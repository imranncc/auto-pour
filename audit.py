def reset_findings(commands, tilt, reset):
    if not reset:
        return []
    if not commands:
        return ['reset during warm-up']
    if tilt and commands[0] == 'forward':
        return ['tilt took priority']
    if 'return' in commands and 'reverse' in commands:
        tail = commands[commands.index('reverse')+1:commands.index('return')]
        if 'stop' not in tail:
            return ['no explicit stop before return']
    return []
