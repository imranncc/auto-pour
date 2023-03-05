# Expose warm-up travel and the first invalid servo request

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. Saved cup_extend and configured angular range.

The extension counter starts at −90 and advances even while the window fills. Equality at 100 continues movement. The review flags the first request above +90.

## Alternative and cost

Clamping hides a missing exit. Emitting a range diagnostic adds a model boundary that the original assignment lacks.

## Review

Expect −85 first, +90 at step 36 and a +95 warning at 37 on persistent low input.

The driver response and mechanical limits remain unknown.
