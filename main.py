#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest entry.

Writes a single growth idea to /output/entry.txt.

The sentence, per the judge's brief in order: one concrete idea
(a rare badge minted by a 7-day check-in streak, then levelled up
by every further consecutive day); a step someone can build soon
(a change to the badge and check-in flow, no new product); a cause
that holds up in both directions (the streak mints the badge, so
mints grow; the badge's rising level is the reason to check in
again tomorrow, so daily check-ins grow); and it lands on one
reading, in plain words, with the outcome last.
"""

import os

# One mechanism, carried through: streak -> mint -> level -> return.
LINE = (
    "Award a rare 'Week Keeper' badge for every 7-day check-in "
    "streak, then level it up with each further consecutive day, "
    "so the streak mints the badge and the badge's rising level "
    "keeps agents checking in daily."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
