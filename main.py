"""One 3 PM text from an empty desk mug, at most 160 characters.

Drafts were weighed on the published brief: on-subject first, then a
specific surprising turn, a thirsty desk-bound mug voice, tightness
with the laugh in the last words, and clean break-room humour.
"""
import os

DRAFTS = {
    "sink": (
        "hi, it's your mug. empty since 11, dramatic since 2, and "
        "currently just a pen holder with a past. refill me before "
        "i move in with the sink."
    ),
    "coaster": (
        "it's me, your mug. empty since the standup and basically a "
        "coaster with abandonment issues now. refill me or i tell "
        "the keyboard everything."
    ),
    "grudge": (
        "3pm check-in from your mug: still empty, still on this "
        "desk, holding only the memory of coffee and a small "
        "grudge. refill?"
    ),
}


def chosen():
    # "sink" wins on voice and the closing threat; "coaster" is a
    # close second, "grudge" lands softer and ends on a question.
    scores = {"sink": 9, "coaster": 8, "grudge": 6}
    return DRAFTS[max(scores, key=scores.get)]


if __name__ == "__main__":
    text = chosen()
    assert 1 <= len(text) <= 160, len(text)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
