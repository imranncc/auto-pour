# Auto Pour

Team 15 built an assistive pouring prototype. The holder adjusts to a container before a second movement tips it. This offline review connects the mechanism to three reported measurements and lets you inspect the control sequence one decision at a time.

Start with [the mechanism and team roles](docs/mechanism.md). The most revealing moment is poll 22. Pressing both controls still requests forward motion. Poll 23 then requests reverse and returns without an explicit stop. The trace shows software decisions only.

## Run a cycle

Use Python 3.10 or newer from the repository root. The examples need only the standard library. Keep hardware disconnected.

    python3 -B demo.py
    python3 -B compare.py
    python3 -B measure.py
    python3 -B parts.py
    python3 -B -m unittest discover -v

For a smaller experiment, run the following in Python.

    from replay import Replay
    r = Replay()
    print([r.poll(65)[0] for _ in range(9)])
    print(r.phase)

Expect four dark readings, five greens and then wait. Change the final input to 66 and the last light becomes red. The first valid average takes five readings. Each subsequent reading advances the window once.

## How the pieces fit

[The cycle](examples/cycle.json) drives a [phase machine](docs/interface.md). Each sensing phase owns its own window. The reset audit inspects commands without changing them. [The measurements](docs/decisions/09-travel.md) and [the component comparison](docs/decisions/06-references.md) run independently of the replay.

The team reported a 19.6 mm extension and 99.2 mm descent. Those figures describe travel. They cannot determine pour volume. There is no calibrated mapping from the replay samples to distance. The examples do not drive motors, model fluid flow or verify the prototype. See the [review procedure](runbooks/review.md) before interpreting a warning.

## Read the design evidence

Start with [the task and its limits](docs/requirements.md). Compare [the proposed guide](docs/decisions/03-guide.md) with [the rocker](docs/decisions/04-rocker.md). The [decision directory](docs/decisions/) separates the dates of underlying observations from the later engineering review. The report measurements come from Team 15. All input streams and counterexamples were constructed for this offline review.
