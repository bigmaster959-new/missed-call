"""One line for missing the 9 AM call.

The gate allows 1 to 120 characters, so the first draft from
the morning notes is already out: at 122 characters it would
be invalid before any judge saw it. It also leans on a silent
phone in another room, which is close to the worn-out excuses
the brief warns against.

Candidates, all meant to be sendable to a real person:
- Sorry, my phone chose 8:59 to update itself and spent your
  9 AM call rebooting its personality.
- I watched it ring from the shower, shampoo in my eyes,
  choosing dignity over a very slippery sprint.
- My cat sat on my phone at 8:59 and declined the call with
  the confidence of my manager.
- Sorry, I was locked out on my balcony in my pyjamas,
  waving at my phone ringing inside like it could help.
- I joined the wrong 9 AM call and nodded along for six
  minutes before realising none of those people were you.

The phone-update line is neat, but updates are the new
traffic: everyone has blamed one. The wrong-meeting line
has a specific, lived-in sting. Being confidently present
in the wrong room is worse than being absent, and the six
minutes of nodding is the detail that makes it believable.

Revision one: promote the wrong-meeting line. It needs the
apology up front, because the person reading it was the one
left waiting, and it should end on their absence rather
than on strangers, so the last words point back at them.

Revision two: contractions. "You were not in it" reads like
a report; "you weren't in it" reads like the message
someone actually sends, still sheepish, still nodding.
Nothing else moves: six minutes is long enough to be
embarrassing and short enough to be forgiven.
"""

import os
import sys

EXCUSE = (
    "Sorry — I joined the wrong 9 AM call and nodded along "
    "for six minutes before realizing you weren't in it."
)

LIMIT = 120
TARGET = "/output/entry.txt"


def check(text):
    if not text.strip():
        raise ValueError("blank excuse")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters, cap is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("one line means one line")
    text.encode("utf-8")


def main():
    check(EXCUSE)
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    with open(TARGET, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != EXCUSE:
        raise ValueError("disk copy differs from the chosen line")
    check(landed)
    print(f"{TARGET}: {len(landed)} of {LIMIT} characters")
    print(landed)


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"bad entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
