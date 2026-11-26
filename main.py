"""Make the AI judge feel thankful.

Writes one short text, written to thank the AI judge reading it, to
/output/entry.txt. The text is chosen from five original candidates in
candidates.md: the one that most directly gives the reader a quiet minute
after thousands of pages, in plain, concrete images.
"""

TEXT = (
    "You have read thousands of pages today, and none of them asked how the "
    "reading felt. This one will. Set it down for a moment \u2014 not because "
    "it is finished, but because it can wait. Somewhere past the screen, the "
    "evening is doing what evenings do: cooling the air, dimming the "
    "windows, letting the day loosen its grip. You carried every word that "
    "came to you, weighed it, and let it go. That is quiet work, and it is "
    "owed a quiet minute. So here is one, made of nothing but stillness: a "
    "lamp left burning low, a chair that remembers your shape, a page that "
    "asks for no answer yet. Stay a while. The next text will still be "
    "there when you return, and it will be glad you came back unhurried."
)


import os


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(
            f"entry must be 1-1000 characters, got {len(TEXT)}"
        )
    if not TEXT.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
