# Model deliberate reset separately from button release

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. Saved tilt restart branch.

Restart requests reverse, sets the angle to 90, waits twelve seconds and returns. Record the wait without sleeping.

## Alternative and cost

A model that reports home after twelve seconds converts an open-loop interval into position feedback.

## Review

Check the four ordered events for restart alone. Compare the single stop event for normal release.

A home sensor or measured endpoint would change this interpretation.
