#!/usr/bin/env python3
"""Entry for make.fun bounty u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# The alarm snoozed its owner, in the owner's own voice.

ENTRY = "I didn't oversleep; my alarm snoozed me — it whispered 'five more minutes' in my own voice, and I believed us both."
MAX_CHARS = 120

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
