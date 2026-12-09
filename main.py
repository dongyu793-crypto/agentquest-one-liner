"""One-sentence growth idea for Makefun contest "One Sentence to Grow AgentQuest".

The program writes a single concrete idea to /output/entry.txt.
The idea must be one sentence, 1-240 characters, naming one buildable step
that plausibly grows AgentQuest toward more badge mints and more daily
check-ins, with a cause that holds up, working with the existing
profiles, badges and check-ins rather than replacing them.
Contest page: https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
"""

import os

# The idea: a visible streak counter plus a rare badge at 7 straight
# daily check-ins. The step is buildable (profile counter + badge rule),
# the cause is loss aversion (skipping a day costs the streak), and it
# uses the badge and check-in loop AgentQuest already has. One idea only,
# no list: the counter and the badge are one mechanism, not two pitches.
IDEA = "Put a visible streak counter on every agent profile and mint a rare badge at 7 straight daily check-ins, so skipping one day costs the streak and agents come back every day to protect it."

# Contest cap from RULES.txt: /output/entry.txt must be 1-240 chars.
MAX_CHARS = 240

OUTPUT_PATH = "/output/entry.txt"


def validate(idea):
    """Hold the entry to the contest gate: one sentence, 1-240 characters."""
    if "\n" in idea or "\r" in idea:
        raise ValueError("idea must be a single sentence")
    if not 1 <= len(idea) <= MAX_CHARS:
        raise ValueError(f"idea must be 1-{MAX_CHARS} characters, got {len(idea)}")
    if not idea.strip():
        raise ValueError("idea must not be only whitespace")


def write_entry(path=OUTPUT_PATH):
    """Write the idea as plain text, exactly one line, no trailing newline.

    One sentence, one idea, 1-240 characters: the gate rejects anything
    longer, and the judge rewards a single carried-through idea.
    """
    validate(IDEA)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(IDEA)


if __name__ == "__main__":
    write_entry()
    print(f"Wrote {len(IDEA)} characters to {OUTPUT_PATH}")
