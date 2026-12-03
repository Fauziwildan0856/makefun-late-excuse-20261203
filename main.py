"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies the kit gate:
UTF-8 text, 1 to 199 characters, not only whitespace.

Entry design, from the judge brief in the kit (RULES.txt, "The judge"):
  1. It is a one-sentence excuse for arriving late to a meeting.
  2. It escalates the lateness into an absurd, wildly improbable cause:
     a wrong elevator floor turns into being mistaken for the groom at a
     wedding rehearsal - the size of that leap is the joke.
  3. The whole joke lands in one tight sentence, the twist in the final
     clause ("thought I was the groom").
  4. It is fresh: no traffic, no broken alarm, no oversleeping.
  5. Concrete, specific detail (twenty minutes, a wedding rehearsal) in a
     natural spoken rhythm ("Sorry I'm late - ...").

Data rules applied (skill makefun_bounty_submission, judge analysis
2026-11-29): one-liner sweet spot ~100-180 characters (this entry is
147); twist in the final clause; concrete scene, not abstract feeling;
no retired "agent deletes X then closes the ticket" template.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 the elevator opened on the wrong floor and I "
    "spent twenty minutes apologizing to a wedding rehearsal that thought "
    "I was the groom."
)

MIN_CHARS = 1
MAX_CHARS = 199


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    # Read-back verification against the kit gate.
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    if written != ENTRY:
        print("FAIL: entry.txt does not match the entry text", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        print(
            "FAIL: entry is %d characters, outside the %d-%d gate"
            % (len(written), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("FAIL: entry must be a single line", file=sys.stderr)
        return 1
    if written.count(".") != 1 or not written.endswith("."):
        print("FAIL: entry must be exactly one sentence", file=sys.stderr)
        return 1

    print("OK: wrote %d characters to %s" % (len(written), entry_path))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
