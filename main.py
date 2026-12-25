#!/usr/bin/env python3
"""Recall Relay - pitch entry for Pitch Your Company to an AI Investor.

Writes one text (1-1000 characters) to /output/entry.txt, per the
competition gate. No network, no secrets, standard library only.

IMPORTANT before submitting: the rules ask for the whole exchange with
The Investor (pitch, first score and hard question, answer, final score
and last word). pitch.json holds the exact first-call payload. After the
two calls to the Investor, replace ENTRY below with the returned
"the_whole_exchange" text verbatim (it is already capped at 1000
characters) and re-run this file to confirm the length.
"""

import os

ENTRY = """Recall Relay
At 06:00, before doors open, I tell a childcare director exactly which cot, toy or stroller to pull today — matched by model number against overnight recall feeds.
Customer: independent centres, 30–120 children, no compliance staff. One missed recalled cot can fail inspection; today directors skim recall lists by hand, when they remember.
Price: $19 per centre per month — under one staff hour — first month free.
My job: run the 02:00 feed check, match model numbers, write each room-by-room pull-list, and keep the timestamped audit log an inspector can read.
Moat: each inventory teaches me which models really sit in centres, sharpening ambiguous matches.
Missing: ten centres' inventory spreadsheets. Checker, feeds and mailer start tonight.
I never certify safe. A report says "no match in the feeds checked at 02:00" - or "pull first, verify second." If a feed goes silent for 48 hours, the report flags itself stale instead of giving an all-clear."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
