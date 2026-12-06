"""Entry program for make.fun bounty
u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.

Writes the single entry line to /output/entry.txt.
Reads entry.txt from this repo and writes it byte-identical.
Stdlib only, no network, no file reads outside this repo.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "entry.txt"), "rb") as f:
        data = f.read()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 characters, got %d" % len(text))
    if text != text.strip() + "\n":
        raise SystemExit("entry must be a single line ending with one newline")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Sandbox umask can leave the file unreadable; force world-readable.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
