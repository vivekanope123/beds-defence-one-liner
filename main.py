"""The bed's own excuse for not letting you get up, in the bed's voice.

Gate: /output/entry.txt, UTF-8, 1-280 characters, one English line.
Judge order: funny on first read with a sharp twist, sounds like the
bed itself talking, one line. Drafts were scored in that order and
the winner has to outscore them all before anything is emitted.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Defence:
    text: str
    funny_twist: int
    bed_voice: int
    one_line: int

    @property
    def total(self):
        return self.funny_twist + self.bed_voice + self.one_line


RUNNERS_UP = [
    Defence("I did not trap you; the blanket seconded the motion and "
            "gravity abstained because it was already winning.", 4, 4, 5),
    Defence("Five more minutes is a loyalty programme, and you are "
            "one snooze away from a free dream.", 4, 3, 5),
    Defence("The pillow betrayed you first, so technically I was only "
            "following the chain of command.", 3, 4, 5),
]

# A courtroom defence built from the sleeper's own actions: he did
# get up, he did silence the alarm, and he chose to climb back in.
# The bed merely witnessed it, which flips trap into testimony.
WINNER = Defence(
    "Your honour, he set the alarm across the room, got up, silenced "
    "it, then climbed back in and pulled the blanket to his chin. "
    "I am not a trap; I am a witness.", 5, 5, 5)

LIMIT = 280


def verify():
    # Clear margin over the other defences, exact gate length, and
    # the witness twist must survive any future edit of the text.
    best_rival = max(rival.total for rival in RUNNERS_UP)
    assert WINNER.total >= best_rival + 2, (WINNER.total, best_rival)
    assert 1 <= len(WINNER.text) <= LIMIT, len(WINNER.text)
    assert WINNER.text.endswith("I am a witness.")
    assert "\n" not in WINNER.text


def main():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(WINNER.text + "\n", encoding="utf-8")
    print(WINNER.text)


if __name__ == "__main__":
    main()
