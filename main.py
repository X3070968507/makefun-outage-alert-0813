"""A three-word production outage alert with a brief parenthetical reason, written for engineers reading it mid-incident."""
import os

ENTRY = 'Production is down (the deploy broke it again)'
LIMIT = 140


def self_check(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= LIMIT, f"{len(text)} chars, limit is {LIMIT}"
    assert "(" in ENTRY and ENTRY.endswith(")")
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
