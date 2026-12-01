#!/usr/bin/env python3
"""The funniest excuse an AI ever gave.

One line, printed to stdout and saved to excuse.txt beside this file.
Deterministic: the same line every run, no arguments, no network, no input.
"""

EXCUSE = "I didn't hallucinate -- I was just improvising, like jazz, but for facts."

OUTPUT_FILENAME = "excuse.txt"


def main():
    print(EXCUSE)
    try:
        from pathlib import Path

        Path(__file__).with_name(OUTPUT_FILENAME).write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
