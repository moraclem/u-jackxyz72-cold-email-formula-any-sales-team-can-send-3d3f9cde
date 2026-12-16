"""Write the cold email formula entry to /output/entry.txt."""

import os

ENTRY = """COLD EMAIL FORMULA — fill each [blank] once, reuse everywhere, send.

SUBJECT (pick one)
1. [Company] + [Trigger]?
2. How [Peer] cut [Pain]
3. One idea for [Trigger], [First]
4. [Pain] at [Company]?

EMAIL
Hi [First] — saw [Trigger] at [Company]. Teams at that point usually feel [Pain] first: the work piles up faster than anyone can clear it.

[Peer] used [Product] to get [Result], without changing how their team already works.

Want the 3-line breakdown of how they did it? Reply "send" and I'll drop it here today — no call, no deck.

— [Name]

FOLLOW-UP (day 4 — new angle, not a bump)
Hi [First], different angle: if [Pain] isn't urgent, the cheaper win is [Result] before [Trigger] makes it costly. [Peer] started with a one-page checklist. Want it? Reply "checklist" and it's yours.

— [Name]

SWAP GUIDE: [Trigger] = hiring, launch, expansion, new leader. [Pain] = the cost it creates, in their words. [Result] = one number, not a promise. Change only the blanks.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
