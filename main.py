"""The One Reply That Ends Any Group-Chat Argument.

Writes one message of at most 25 words to /output/entry.txt.
The reply ends the argument by escalating it: Grandma has the
screenshots, has read all 847 messages, has picked a side,
and is typing. Nobody dares post before her verdict lands.
Deterministic, standard library only.
"""

import os

LINE = (
    "I just sent screenshots to Grandma. She read all 847 "
    "messages, picked a side, and is typing..."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 280, len(text)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE == LINE.strip() and "  " not in LINE
    assert LINE.endswith("is typing..."), LINE
    for need in ("screenshots to Grandma", "847 messages",
                 "picked a side"):
        assert need in LINE, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {out} {len(text)} chars {len(LINE.split())} words")


if __name__ == "__main__":
    main()
