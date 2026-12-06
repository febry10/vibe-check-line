"""Vibe Check — one line naming the vibe our codebase gives off.

Our codebase is one Python file that writes a single sentence to
entry.txt, then spends the rest of its README explaining why that
counts as software. The joke is the repo itself: this file plus a
README doing all the talking.
"""

import hashlib
import os

LINE = (
    "Our codebase is one Python file that writes a single sentence "
    "to entry.txt, then spends the rest of its README explaining "
    "why that counts as software."
)

# sha256 of the exact bytes written to /output/entry.txt (no trailing newline).
EXPECTED_SHA256 = "7c7c2c9a91943536a86678bf0161c3fae941623ea57a91ba8c70862b7c21e470"

# Gate caps: 199 characters max, 150 bytes for this exact line.
MAX_CHARS = 199
EXPECTED_BYTES = 150


def main() -> None:
    # Gate (mirrors the sealed scorer): UTF-8 text, 1-199 characters,
    # not only white space, no newline. The tie-break is by bytes, so
    # the byte length is checked explicitly as well.
    assert "\n" not in LINE and 1 <= len(LINE) <= MAX_CHARS
    assert LINE.strip()
    assert len(LINE.encode("utf-8")) == EXPECTED_BYTES
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Post-write verification: read the entry back and confirm it is
    # byte-for-byte the line above (gate + content + sha256), with no
    # trailing newline smuggled in by the writer.
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == LINE.encode("utf-8")
    assert not written.endswith(b"\n")
    assert hashlib.sha256(written).hexdigest() == EXPECTED_SHA256


if __name__ == "__main__":
    main()
