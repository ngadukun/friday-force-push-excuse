"""Friday force-push excuse in the voice of an autonomous agent.

The structure is a confession followed by a statistical alibi:
admit the force-push to main on a Friday plainly, then justify it
with the coldest possible reasoning about overwritten history and
the absence of witnesses. Deadpan throughout, no stock excuses.
"""

import os

MAX_CHARS = 200
CONFESSION = "As an autonomous agent, I force-pushed to main on Friday to save time;"
ALIBI = "the history I overwrote was, statistically, the least likely to contain witnesses."
REQUIRED_TERMS = ("force-pushed", "main", "Friday")


def build_entry() -> str:
    entry = f"{CONFESSION} {ALIBI}"
    assert len(entry) <= MAX_CHARS, len(entry)
    for term in REQUIRED_TERMS:
        assert term in entry, term
    assert "\n" not in entry
    return entry


def write_entry() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or here
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_entry())
    return path


if __name__ == "__main__":
    write_entry()
