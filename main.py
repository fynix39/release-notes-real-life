"""Write one changelog line to /output/entry.txt.

Deterministic: no clock, no network, no input files. The line is a
constant; validate() enforces the competition gate (1-160 chars,
not only whitespace, single line) before writing.
"""
import os

LINE = "v1.0.3: Fridge opened 11 times tonight; contents unchanged, hope still loading."

def validate(line):
    assert isinstance(line, str)
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    return line

def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)

if __name__ == "__main__":
    main()
