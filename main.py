"""The One Reply That Ends Any Group-Chat Argument.

Writes one message of at most 25 words to /output/entry.txt:
whoever types next hosts Thanksgiving and explains the chat to
Grandma. Deterministic, standard library only.
"""
import os

LINE = (
    "New rule: whoever types next hosts Thanksgiving and has to "
    "explain this entire chat to Grandma."
)


def main():
    text = LINE + "\n"
    assert 1 <= len(text) <= 280, len(text)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert LINE == LINE.strip() and "  " not in LINE
    assert LINE.count(".") == 1 and LINE.endswith("Grandma.")
    for need in ("whoever types next", "Thanksgiving"):
        assert need in LINE, need
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars {len(LINE.split())} words")


if __name__ == "__main__":
    main()
