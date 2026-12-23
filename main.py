#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line — make.fun entry.

Writes a single funny line of at most 160 characters: the New Year's
resolution the writer already broke, and how they broke it. Writes to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR when the harness sets it.
"""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "I lasted 7 minutes into my no-sugar January: at 12:07 a.m. I ate "
    "14 emergency gummy bears I'd hidden in my gym bag for exactly "
    "this emergency."
)


# Gate: exactly one line, 1-160 chars, no BOM, no edge whitespace.
def validate(text: str) -> None:
    # Gate checks mirroring the sealed scorer: one line, 1-160 chars.
    if text.startswith("﻿"):
        raise ValueError("entry must not start with a UTF-8 BOM")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    raw = target.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise RuntimeError("entry file must not carry a UTF-8 BOM")
    written = raw.decode("utf-8")
    if written != ENTRY:
        raise RuntimeError("round-trip mismatch: file content differs from entry")
    digest = hashlib.sha256(raw).hexdigest()
    if digest != hashlib.sha256(ENTRY.encode("utf-8")).hexdigest():
        raise RuntimeError("round-trip digest mismatch")
    validate(written)
    print(f"wrote {len(written)} chars to {target} sha256={digest}")


if __name__ == "__main__":
    main()
