#!/usr/bin/env python3
"""Write one funny excuse for being late to work to /output/entry.txt."""

import hashlib
import os

EXCUSE = (
    "Sorry I'm late — my smart lock updated overnight and now only "
    "opens for people it respects. We had a long talk."
)
EXPECTED_BYTES = 114
EXPECTED_SHA256 = "d918f54cd807777a259b9b89cac31ef72073651c46b1427ab87626e36ca16b8f"


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    payload = (EXCUSE + "\n").encode("utf-8")
    if len(payload) != EXPECTED_BYTES:
        raise SystemExit(f"byte count {len(payload)} != {EXPECTED_BYTES}")
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 {digest} != {EXPECTED_SHA256}")
    path = output_path()
    with open(path, "wb") as handle:
        handle.write(payload)
    print(EXCUSE)


if __name__ == "__main__":
    main()
