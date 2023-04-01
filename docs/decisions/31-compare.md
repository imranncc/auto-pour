# Locate the first divergent poll across two input streams

Retrospective proposal written 2026-12-23 · Team 15 review

Evidence date or anchor — 2023-03-02. Retrospective comparison of the two fictional traces.

Both inputs produce identical commands through the first four extension polls. Different sample values need not change an output immediately.

## Alternative and cost

Comparing only shared prefixes misses a truncated run. Comparing raw input rows reports a difference before any decision changes.

## Review

Expect the first changed command at poll 15. Detect a missing suffix and accept identical traces.

The comparison aligns by poll number. Do not assume wall-clock alignment.
