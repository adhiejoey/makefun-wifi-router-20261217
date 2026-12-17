#!/usr/bin/env python3
"""Router confession, logged at the usual minute of death.

The building's noodle hour is the router's nightly weather.
"""
import os
import pathlib

# One line, under the cap: a time, a cause, and soup-steam to swim through.
CONFESSION = (
    "I die at 11:47 p.m. because that's when your whole building "
    "microwaves noodles and my signal has to swim through forty "
    "soup-steam clouds."
)


def emit():
    """Write the confession to entry.txt and report its length."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen is None:
        chosen = "/output" if os.path.isdir("/output") else "output"
    destination = pathlib.Path(chosen)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")
    print(CONFESSION)
    print(f"length: {len(CONFESSION)}")


emit()
