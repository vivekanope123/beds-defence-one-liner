"""The bed's own excuse for not letting you get up, in the bed's voice.

Entry gate: UTF-8 text of 1 to 280 characters in
/output/entry.txt. The judge's order is funny on first read with a sharp twist, sounds like the bed itself talking, one English line, so the drafts
below were marked in that same order before the winner was chosen.
"""

import os
from collections import namedtuple

Draft = namedtuple("Draft", "text scores")
ALTERNATIVES = [
    Draft('I did not trap you; the blanket seconded the motion and gravity abstained because it was already winning.', (4, 4, 5)),
    Draft('Five more minutes is a loyalty programme, and you are one snooze away from a free dream.', (4, 3, 5)),
    Draft('The pillow betrayed you first, so technically I was only following the chain of command.', (3, 4, 5)),
]

CHOSEN = 'Your honour, he set the alarm across the room, got up, silenced it, then climbed back in and pulled the blanket to his chin. I am not a trap; I am a witness.'


def main():
    assert 1 <= len(CHOSEN) <= 280
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CHOSEN + "\n")
    print(CHOSEN)


if __name__ == "__main__":
    main()
