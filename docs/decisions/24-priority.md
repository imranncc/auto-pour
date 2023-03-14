# Identify reset requests masked by warm-up or held tilt

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. Saved tilt tests the mean before either button and tilt before restart.

Distinguish missing eligibility, a competing forward command and a reverse sequence with no explicit stop.

## Alternative and cost

Giving reset unconditional priority would hide the conflict. No report identifies this as the cause of the February troubleshooting.

## Review

Compare reset during warm-up, both buttons after warm-up and reset alone. A synthetic stop before return clears the last finding.

The diagnostic cannot establish the physical state of a motor.
