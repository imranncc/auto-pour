# Measure how long a single high sample delays placement

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. Derived from the saved filter and indicator logic.

Resetting the count leaves the high value in the filter until five more readings arrive. Measure this delay in polls.

## Alternative and cost

Clearing the window on red would produce four dark polls. Keeping the earlier streak would reopen the gate too early.

## Review

After eight 65s and one 70, expect five reds including that outlier and then five greens.

Do not convert polls into elapsed device time without sampling evidence.
