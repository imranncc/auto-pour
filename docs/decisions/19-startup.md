# Compare the startup command with the first lift request

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. Top-level maximum command and local counter initialization.

The saved program initializes the servo at maximum. The local lift counter starts separately. The nominal gap from +90 to −85 is 175 degrees.

## Alternative and cost

Continuing the counter from maximum would issue +95 immediately. A command difference is insufficient to determine actual travel.

## Review

Use a first sample above threshold. Warm-up still yields a signed request change of −175 degrees.

Measure the initial position before interpreting a discontinuity as motion.
