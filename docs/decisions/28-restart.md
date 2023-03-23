# Check that a reset pulse is not queued across phases

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. The saved restart check is local to tilt.

A pulse during extension is absent when tilt becomes eligible. A held reset is a different input.

## Alternative and cost

A queued event could trigger reverse on entering pour even after release. An operator cannot infer persistent cancellation from a momentary press.

## Review

Apply restart at the end of extension and release before tilt. After warm-up expect stop and remain in pour.

Reopen priority and cancellation design before any physical implementation.
