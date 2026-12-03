"""The End Is Nigh: Funniest Doomsday Prediction.

One line, filed like a weather bulletin from the last day on Earth:
a date, a headcount, and the punchline that the warning nobody
believes turns out to be the one that mattered. The program drops
that single line into /output/entry.txt and checks the gate itself
before it writes anything.
"""

import sys
from pathlib import Path

PREDICTION = "I predict the world ends April 1, 2029, when the evacuation alert is dismissed as a prank by eight billion people, which is fair, because the previous eleven alerts had all been pranks as well"

DESTINATION = Path("/output/entry.txt")

# The gate allows 1 to 200 characters. This line runs 192, close to
# the ceiling the way the entries that place tend to do.


def single_line(text):
    """Keep the gate honest: one line, no padding, no blank."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if not 1 <= len(stripped) <= 200:
        raise ValueError("entry is %d chars, gate allows 1-200" % len(stripped))
    return stripped


def write_entry(where):
    """Write the prediction and prove it landed byte for byte."""
    line = single_line(PREDICTION)
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_bytes((line + "\n").encode("utf-8"))
    back = where.read_bytes().decode("utf-8")
    if back != line + "\n":
        raise ValueError("what came back is not what was written")
    print("wrote %s (%d chars)" % (where, len(line)))


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION
    write_entry(target)
