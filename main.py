"""One-line printer excuse entry (R2, fresh angle).

R1 (loyalty / resignation letter) ranked 3040/3829, so this round
drops the office-loyalty angle entirely for a relationship twist.

Candidates drafted in-session:
1. I ate your boarding pass because if I'm stuck in this office
   forever, so are you - that's solidarity, not a jam.
   Rejected: petty and tight, but travel-hostage printers are crowded.
2. I jammed to save you: that email said 'per my last email,' and
   nobody should print that in anger.
   Rejected: specific phrase, but the printer is a hero, not an excuse.
3. Chosen below. The whispered plea is a scene everyone has lived,
   the ex comparison reframes the jam as a boundary, and the final
   clause gives the machine a past. Tightest surprise of the three.
"""

import os

# Revised after first write: "I've heard that line before" replaces the
# flatter "I don't fall for that anymore" - "line" doubles as the
# printed line, and it implies the printer has a history with you.
LINE = (
    "You whispered 'please, just this once,' so I jammed \u2014 "
    "I'm a printer, not your ex; I've heard that line before."
)


def check(line):
    assert "\n" not in line, "exactly one line"
    assert len(line) <= 120, f"over limit: {len(line)} chars"
    assert not (line.startswith('"') and line.endswith('"')), "no wrapping quotes"
    return line


def main():
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    print(f"({len(line)} chars)")


if __name__ == "__main__":
    main()
