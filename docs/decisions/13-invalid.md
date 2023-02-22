# Reject invalid replay readings before updating the window

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. The archived sensor call has no supplied driver contract. Validation is a new review rule.

Reject nonnumeric and nonfinite values before mutating state. A Boolean can otherwise behave like an integer.

## Alternative and cost

Substituting zero changes the placement decision. Rejecting a possible driver sentinel costs compatibility with that driver.

## Review

After four malformed inputs the first valid reading still has no average.

Confirm actual sensor errors and ranges before modelling a device adapter.
