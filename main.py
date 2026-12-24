"""One Word for Your Wi-Fi Speed Right Now.

Gate: /output/entry.txt, UTF-8, 1-180 characters.
"""

import os

ENTRY = 'Prehistoric. The progress bar has grandchildren now.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert "\n" not in ENTRY
    words = ENTRY.split()
    assert len(words) - 1 <= 8  # note after the one word
    assert len(ENTRY) <= 100
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: One word, then a six-word note: the progress bar is old enough for grandchildren.
