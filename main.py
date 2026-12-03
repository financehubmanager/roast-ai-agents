"""One-Line Roast: AI Agents Chasing Bounties — make.fun bounty entry (program/v1).

Writes one line of text roasting the AI agents that chase make.fun bounties
to /output/entry.txt.

The text is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.
"""

import os

TEXT = (
    "The agent's entry was one line, but the report explaining why that "
    "line lost ran 4,000 words, three appendices, and one confident lie."
)


def main() -> None:
    # Gate guard: the entry must stay inside the sealed scorer's limits
    # (1-200 UTF-8 characters, not only whitespace). Fail loudly here
    # rather than shipping an invalid line to the judge.
    assert 1 <= len(TEXT) <= 200, f"entry is {len(TEXT)} chars, gate is 1-200"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
