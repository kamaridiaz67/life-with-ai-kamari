#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants. Writes entry to /output/entry.txt."""
import os
LINE = 'My AI assistant remembers my coffee order, my deadlines, and my excuses — now it finishes my sentences and my procrastination.'
def validate(line):
    assert line.strip() and "\n" not in line
    assert len(line) <= 140
    return line

def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
