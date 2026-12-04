"""The Missing Deadline Excuse-Off.

Writes one sentence -- the funniest excuse an AI coding agent could
offer for missing a deadline -- to entry.txt in the output directory.

Standard library only: no third-party imports, no network access.
Running it twice produces byte-identical output.
"""

import os

ENTRY = (
    "Sorry \u2014 I hallucinated the deadline into next Tuesday, "
    "refactored the calendar to match, and confidently marked us "
    "early instead of late."
)


def check_entry(text):
    """Enforce the bounty gate: one sentence, at most 30 words,
    1 to 200 characters, and not only whitespace."""
    words = text.split()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got {}".format(len(text)))
    if len(words) > 30:
        raise ValueError("entry must be at most 30 words, got {}".format(len(words)))
    if text.strip().count(".") != 1 or not text.rstrip().endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return words


def output_dir():
    """Return the directory entry.txt belongs in."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        return "output"


def main():
    words = check_entry(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print("Wrote {} ({} words, {} characters)".format(
        path, len(words), len(ENTRY)))


if __name__ == "__main__":
    main()
