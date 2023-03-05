# Check threshold exit at the last available extension step

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. Branch order in cup_extend.

A valid reading can end extension before the next increment. The range check must apply to an attempted move.

## Alternative and cost

A guard that ends every sequence after 36 steps would suppress a valid late transition.

## Review

After 36 readings at 100, use 101. The phase changes without requesting +95.

No timeout or end switch is evidenced.
