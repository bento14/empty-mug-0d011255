#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters (make.fun entry).

One text message from an empty desk mug at 3 PM, written to
entry.txt and nothing else: no trailing newline, no second line.
Before writing, the program proves the text would pass the
competition's own gate (UTF-8 text of 1 to 160 characters, not
only whitespace) and dies loudly instead of shipping a text that
would fail.

The joke: the mug has sat empty all afternoon watching its owner
type "per my last email" for the sixth time. The refill is not
just for the mug -- it is the only thing standing between the
inbox and a seventh. The count carries the laugh, so the count
gets the last word.

Second editing pass (read aloud, after the head-to-head gate in
CANDIDATES.md): v1 read "It's 3pm, I'm empty, and I've watched
you type 'per my last email' six times. Refill me before you
send the seventh." The rewrite opens as a text ("Your mug,
3pm:") so the speaker and the hour land in the first three
words, trades "I've watched you type ... six times" for the
tighter "watching you type ... for the sixth time", and cuts
"you send" so the text ends on "the seventh" -- 109 characters,
every word earning its place.
"""

import os
import sys

MAX_CHARS = 160

# The text in its three beats: the mug texting at 3 PM, the sixth
# "per my last email" it has sat through empty, and the refill
# that has to arrive before the seventh.
SENDER = "Your mug, 3pm: empty,"
WITNESS = "watching you type 'per my last email' for the sixth time."
PLEA = "Refill me before the seventh."


def build_text():
    """Join the three beats into the single entry text."""
    return "%s %s %s" % (SENDER, WITNESS, PLEA)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the text could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    # Second pass, after re-reading the judge brief: the brief asks
    # for one clean joke whose last words carry the laugh, so also
    # prove the text names the mug, the hour and the refill, ends
    # on the punch word, and has no doubled spaces from the join.
    lowered = text.lower()
    for needle in ("mug", "3pm", "empty", "refill"):
        if needle not in lowered:
            failures.append("entry must mention %r" % needle)
    if not text.endswith("the seventh."):
        failures.append("entry must end on the punch word")
    if "  " in text:
        failures.append("entry must use single spaces")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    text = build_text()
    failures = gate_failures(text)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
