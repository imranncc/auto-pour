# Verify that waiting for lift consumes no decision samples

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. The saved lift loop reads a button only.

Waiting can last an arbitrary number of polls. Neither a high sensor value nor a tilt request during this phase may prefill extension.

## Alternative and cost

An always-on filter would let the next high sample bypass the four initial steps.

## Review

Wait for 20 polls at 120 with tilt held. Request lift and confirm four angle commands before tilt is enabled.

The offline poll model makes no CPU or latency claim.
