#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts - make.fun entry.

Writes one line (<=199 chars) to /output/entry.txt: the "your session has
expired, please log in again" notice, rewritten as funny and as painful as
possible.

The joke: it starts as the notice you already know, then itemises exactly
what the timeout just cost you - the unsaved work, the cart that forgot you -
and lands on the final sting: the only way back in is a password you
definitely don't remember. Setup up front, punchline on the last words, no
padding, no restating the notice, no explaining the joke.
"""
import os

LINE = (
    "Your session has expired. Your unsaved work is gone, your cart has "
    "forgotten you, and to get any of it back you must log in with the "
    "password you definitely don't remember."
)

MAX_LEN = 199


def main():
    assert 1 <= len(LINE) <= MAX_LEN, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert "session has expired" in LINE, "line must rewrite the expired-session notice"
    assert "log in" in LINE, "line must keep the login ask"
    # Punchline check: the sting lands on the final words, not up front.
    assert LINE.endswith("don't remember."), "punchline must land on the last words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
