# Diagnose shifted polls before interpreting a range fault

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-08. Review procedure derived from the source and report.

Separate early transition errors from persistent low readings. Use the first difference before inspecting an endpoint.

## Alternative and cost

Changing the angle limit to make the trace finish would erase the failure.

## Review

Run compare.py and check the competing outputs at 15 against the runbook.

Repeat from clean copies when a fixture or control branch changes.
