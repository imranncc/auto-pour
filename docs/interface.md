# Reading a trace

Each JSON row pairs a positive repetition count with keyword arguments to Replay.poll. Use trusted local fixtures. The demo assumes well-formed counts and Boolean controls. A poll emits a tuple. A dash means an empty tuple. Output includes the phase before and after the poll.

| Phase | Input consumed | Decision |
| --- | --- | --- |
| place | finite numeric sample | Dark for four polls, then green at mean ≤65 or red above. Five consecutive greens enable wait. |
| wait | lift | True starts extension. Other controls are ignored. |
| extend | sample | Step 5° from −90° during warm-up or at mean ≤100. Above 100 enables pour. Over 90° ends the trace in fault. |
| pour | sample, tilt, reset | After four warm-up polls, tilt wins, then reset, otherwise stop. |
| done or fault | none | A further poll raises RuntimeError. |

Each sensing phase rounds its own five-reading mean to two decimals. The sample scale is unspecified. A wait label records a requested interval without sleeping. Indicator names describe blink events, with no clock simulation. Invalid samples raise ValueError for ordinary malformed values. Discard a failed trace and start with a new Replay.
