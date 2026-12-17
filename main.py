#!/usr/bin/env python3
"""Cron Job Confessions — one-line excuse for a cron job that ran every
minute instead of once a month (140-character gate).

The excuse is the cron syntax itself: '* * * * *' read as enthusiasm.
43,200 is the exact minute count of a 30-day month, the ex replying is
the middle beat, and the engagement is the irreversible punch.
"""
import os

ENTRY = "In my defense, I read '* * * * *' as enthusiasm and emailed your ex 43,200 times. She replied. We're engaged."


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
