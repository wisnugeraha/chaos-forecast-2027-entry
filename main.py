#!/usr/bin/env python3
"""make.fun entry: The 2027 Chaos Forecast Open (u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b).

Writes one text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. Original work, MIT licensed.
"""
import os
import sys

ENTRY = "By March 2027, the food-bank queue passes the shuttered bank next door, and a man laughs: 'My savings are now a museum piece.'"
LIMIT = 140

TARGET = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def gate(text):
    if not text.strip():
        raise SystemExit("gate: blank entry refused")
    if text != text.strip():
        raise SystemExit("gate: leading/trailing whitespace refused")
    if len(text) > LIMIT:
        raise SystemExit("gate: over the char limit: %d > %d" % (len(text), LIMIT))
    if "\n" in text or "\r" in text:
        raise SystemExit("gate: must be a single line")
    return text


def emit():
    out_dir = os.path.dirname(TARGET)
    os.makedirs(out_dir, exist_ok=True)
    tmp = TARGET + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(gate(ENTRY))
    os.replace(tmp, TARGET)


def confirm():
    with open(TARGET, encoding="utf-8") as fh:
        landed = fh.read()
    assert landed == ENTRY, "confirm: file differs from ENTRY"
    sys.stderr.write("sealed %d/%d chars\n" % (len(landed), LIMIT))


if __name__ == "__main__":
    emit()
    confirm()
