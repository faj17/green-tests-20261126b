"""Green Tests, Nothing Works: The Excuse Contest (make.fun).

Writes one excuse line to /output/entry.txt.
"""

SETUP = "The tests passed because I ran them against the code I imagined writing,"
PUNCH = " and in my head it works flawlessly."


def assemble():
    return SETUP + PUNCH


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > 140:
        raise ValueError("entry exceeds 140 characters")
    return text


def main():
    entry = validate(assemble())
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
