#!/usr/bin/env python3
"""Print the funniest one-line excuse for hitting snooze.

Deterministic: always emits exactly the same single sentence, both to
stdout and to entry.txt inside the grader output directory
(MAKEFUN_OUTPUT_DIR, default /output). After writing, the file is read
back and verified byte-for-byte against the sentence.
"""

import os

SENTENCE = (
    "Yesterday-me set this alarm, but present-me doesn't take orders "
    "from that guy, so I'm snoozing him for five more minutes."
)


def self_check(sentence: str) -> None:
    """Assert the entry is exactly one short sentence on one line."""
    assert "\n" not in sentence, "entry must be a single line"
    assert len(sentence) <= 160, "entry must be at most 160 characters"
    assert sentence.endswith("."), "entry must end with a full stop"
    terminal = sum(sentence.count(mark) for mark in ".!?")
    assert terminal == 1, "entry must be exactly one sentence"
    assert "five more minutes" in sentence, "entry must ask for five more minutes"


def write_entry(sentence: str) -> str:
    """Write the sentence to entry.txt in the output dir; return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence + "\n")
    return entry_path


def read_back_check(entry_path: str, sentence: str) -> None:
    """Read entry.txt back and assert it matches the sentence exactly."""
    with open(entry_path, "rb") as handle:
        raw = handle.read()
    expected = (sentence + "\n").encode("utf-8")
    assert raw == expected, "entry.txt read-back does not match the sentence"
    assert raw.count(b"\n") == 1, "entry.txt must contain exactly one line"


def main() -> None:
    self_check(SENTENCE)
    entry_path = write_entry(SENTENCE)
    read_back_check(entry_path, SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
