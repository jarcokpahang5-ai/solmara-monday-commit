#!/usr/bin/env python3
"""Write the Monday Morning Commit Message entry.

The program writes one sentence, in the voice of a git commit
message, explaining why production broke on Monday morning, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Pure Python standard library, deterministic, no network.
"""

import os


def build_message() -> str:
    # Revised: sharper reversal — the hotfix quits because nobody
    # was ever going to replace it properly, which every engineer
    # recognises from their own codebase.
    return (
        "fix: production broke Monday morning because Friday's "
        "temporary hotfix read its own TODO, realised no one would "
        "ever fix it properly, and quit"
    )


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    message = build_message()
    # Gate guard: one sentence, one line, 1-200 characters, not blank.
    assert message == message.strip(), "entry must not have outer whitespace"
    assert "\n" not in message, "entry must be a single line"
    assert 1 <= len(message) <= 200, "entry must be 1-200 characters"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(message)


if __name__ == "__main__":
    main()
