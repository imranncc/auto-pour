# Check which side of the rounded placement limit wins

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. Saved rolling_avg rounds before the comparison. Printed integers lose further precision.

A mean of 65.004 rounds down to 65.00 while 65.006 rounds up. Both would display as 65 when truncated.

## Alternative and cost

Testing a printed integer loses the red case. Testing the unrounded value loses the green case.

## Review

Use four 65s followed by 65.02 or 65.03 and expect green then red in separate runs.

Retain the Python rounding rule until sensor precision is known.
