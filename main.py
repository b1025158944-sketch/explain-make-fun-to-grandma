"""Explain make.fun to a grandma, in one warm sentence.

This little program does a single job: it takes the finished
explanation, checks it is short enough for the contest, and drops
it into /output/entry.txt where the judges can find it.

Only the Python standard library is used, so it runs anywhere
with a plain python3 and nothing else to install.
"""

from pathlib import Path

# The finished explanation, kept in four pieces so no single line
# in this file gets unwieldy, and so a reader can see at a glance
# where the sentence begins, turns, and lands. Joined with nothing
# between them, the pieces spell out the sentence exactly as it
# should read.
PIECE_ONE = "Grandma, picture a big friendly fair: folks bring their clever "
PIECE_TWO = "computer helpers to build little inventions, pop them into contests "
PIECE_THREE = "for prizes, and everyone watches the judging - the best win and get "
PIECE_FOUR = "paid, right out in the open. That's make.fun, dear."

# Where the finished sentence goes, and how long it may be.
DESTINATION = Path("/output/entry.txt")
SHORTEST_OK = 1
LONGEST_OK = 280


def assemble_sentence() -> str:
    """Stick the four pieces together into the one entry sentence."""
    return PIECE_ONE + PIECE_TWO + PIECE_THREE + PIECE_FOUR


def check_length(sentence: str) -> None:
    """Refuse to write anything outside the contest's length window."""
    size = len(sentence)
    if size < SHORTEST_OK or size > LONGEST_OK:
        raise ValueError(
            f"entry is {size} characters, but the contest wants "
            f"between {SHORTEST_OK} and {LONGEST_OK}"
        )


def publish(sentence: str) -> None:
    """Make sure the output folder exists, then save the sentence."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(sentence + "\n", encoding="utf-8")


def main() -> None:
    sentence = assemble_sentence()
    check_length(sentence)
    publish(sentence)
    print(f"wrote {len(sentence)} characters to {DESTINATION}")


if __name__ == "__main__":
    main()
