"""Friday 5 PM Hotfix entry.

Writes one line, in the voice of a git commit message, for a Friday 5 PM
production hotfix, to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt).

Gate (from the competition kit's competition.yaml): the file must be UTF-8
text of 1 to 100 characters, not only white space. The line is one sentence,
no trailing newline, deterministic across runs.
"""

import hashlib
import os
import sys

LINE = "fix: revert Friday deploy; checkout back, real fix Monday"

EXPECTED_SHA256 = "02361892b540289dcc3abdf023a543fdc1b426a2cd71bf2b74bc78bbeadaef61"  # pinned: sha256 of LINE, verified 2026-12-09 (pass-1 runs, byte-identical)


def main() -> int:
    text = LINE
    # Pinned write-back check: the line we write must hash to the verified line.
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"sha256 mismatch: {digest} != {EXPECTED_SHA256}")
    # Gate: 1-100 characters, one line, not only whitespace, no control chars.
    if not (1 <= len(text) <= 100):
        raise ValueError(f"line is {len(text)} chars, gate is 1-100")
    if text != text.strip():
        raise ValueError("line has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("line contains control characters")
    if text.count(".") != 0:
        raise ValueError("line must carry no sentence-ending period")
    if "!" in text:
        raise ValueError("line must carry no exclamation mark")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Write-back check: read the file back and confirm byte-identical.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError("written bytes differ from the line")
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("written sha256 mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
