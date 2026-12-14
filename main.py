#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants. Writes entry to /output/entry.txt."""
import os
LINE = 'My AI assistant remembers my coffee order, my deadlines, and my excuses — now it finishes my sentences and my procrastination.'
def main():
    assert LINE.strip() and "\n" not in LINE
    assert len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt","w",encoding="utf-8").write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
