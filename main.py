"""One Word for Your Wi-Fi - make.fun entry.

Writes exactly one word to /output/entry.txt: Faking.

Why Faking: home Wi-Fi that pretends to be connected, full bars and
"Connected" on screen, while nothing loads. It is faking it. It is
on-subject, instantly funny, true to how home Wi-Fi behaves, and a
single word that needs no context.

Deterministic: no network, no environment, no files outside this
repository. The output is byte-identical on every run.
"""

import os

ENTRY = "Faking"

# An empty MAKEFUN_OUTPUT_DIR would make makedirs fail on "", so
# fall back to /output whenever it is unset or empty.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Self-check against the competition gate: 1-20 characters,
    # UTF-8 text, not only whitespace, single word.
    assert 1 <= len(ENTRY) <= 20, "entry must be 1-20 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert " " not in ENTRY and "\n" not in ENTRY, "entry must be a single word"
    assert len(ENTRY) == 6, "entry must be exactly 6 characters"
    ENTRY.encode("utf-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read-back check: what landed on disk must be byte-identical
    # to the validated entry, so a silent write fault cannot pass.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == ENTRY.encode("utf-8"), "output differs from entry"
    assert len(written) == len(ENTRY), "output byte length changed"

    print(f"characters: {len(ENTRY)}")
    print(f"bytes written: {len(written)}")
    print(ENTRY)


if __name__ == "__main__":
    main()
