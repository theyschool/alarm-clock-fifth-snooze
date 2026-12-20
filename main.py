"""One-line text from an alarm clock after the fifth snooze.

Writes the entry line to /output/entry.txt (gate: 1-139 characters).
"""

import os

LIMIT = 139
LINE = (
    "Fifth snooze? I'm not an alarm anymore, I'm your accomplice — "
    "tell your boss the blanket filed a restraining order."
)


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
