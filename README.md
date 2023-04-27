# Auto Pour

Auto Pour is an assistive pouring prototype. One actuator adjusts the holder to the container. A second actuator tips it. This offline review connects the mechanism to three reported measurements and lets you inspect the control sequence one decision at a time.

Imran Chowdhury finalized the mechanical design, CAD and 3D printing and guided assembly. The team shared the design and fabrication work. Other contributors handled wiring and controller programming. See [the mechanism and contributor roles](docs/mechanism.md).

Watch poll 22 in the demo. Pressing both controls still requests forward motion. Poll 23 then requests reverse and returns without an explicit stop. The trace shows software decisions only.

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

Start with [the task and its limits](docs/requirements.md). Compare [the proposed guide](docs/decisions/03-guide.md) with [the rocker](docs/decisions/04-rocker.md). The [decision guide](docs/decisions.md) separates the dates of underlying observations from the later engineering review. The measurements come from the prototype team’s report. All input streams and counterexamples were constructed for this offline review.
