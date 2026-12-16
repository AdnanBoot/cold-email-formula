#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable cold email formula (<=1000 characters) to
/output/entry.txt: subject-line variants, a short personalized opener
template with clear placeholders, one clear call to action, and a
follow-up message. Copy-paste ready for any product.

Stdlib only. Deterministic: no time, no randomness, no network.
"""

import os

FORMULA = """SUBJECT - pick one:
1. Quick question about [Company]'s [goal]
2. [First Name], a faster way to [outcome]?
3. How [Similar Company] [achieved outcome]

Hi [First Name],

I saw [Company] [specific detail - e.g. launched X, hired for Y, posted about Z]. Most [job title]s I talk to say [pain] slows them down.

We help [similar companies] [outcome] without [usual cost or hassle]. [Proof: one number, customer, or result.]

Worth a 15-minute call on Tue or Thu? Reply with a time that works - or just say "not now" and I'll close the loop.

- [Your Name], [Company] | [Phone]

FOLLOW-UP (send 3 days later):
Hi [First Name], floating this up in case it got buried. Happy to send a 2-line summary first - still worth a quick look?"""


def main() -> None:
    text = FORMULA.strip()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"formula is {len(text)} chars, must be 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
