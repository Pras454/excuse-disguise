"""Funniest Excuse entry: one line, written to /output/entry.txt.

The brief asks for a single English sentence of at most 20 words:
the funniest excuse an employee could actually say to their boss
after completely forgetting an important meeting, judged on humor
first, then originality, then natural delivery.

The line below builds its joke out of a real workplace habit.
People rename sensitive calendar events so nobody books over them
or reads them in a shared calendar. Here that small act of
self-protection backfires completely: the disguise works so well
that it hides the meeting from the one person who needed to see
it. The excuse admits fault, flatters nobody, blames no traffic
and no dog, and the punchline arrives in the last five words,
which is where a spoken excuse needs it.

It is also sayable in one breath to a real boss, which the brief
weighs third: no preamble, no second sentence, no explanation
tacked on after the laugh.
"""

import os

# 19 words, 97 characters: inside the 20-word brief and the
# 150-character gate, short enough to land on the first read.
LINE = (
    "Sorry, I disguised it in my calendar so nobody could book "
    "over it, and the disguise worked on me."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
