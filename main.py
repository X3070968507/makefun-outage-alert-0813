"""A three-word production outage alert with a brief parenthetical reason, written for engineers reading it mid-incident."""
import os

ENTRY = "Everything is fine (third time we've sent this since Friday's 'tiny, safe' deploy)"
LIMIT = 140


def self_check(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= LIMIT, f"{len(text)} chars, limit is {LIMIT}"
    head, _, reason = ENTRY.partition("(")
    assert len(head.split()) == 3, head  # exactly three words before the parenthesis
    assert reason.endswith(")") and len(reason) > 10  # a real parenthetical reason
    assert "deploy" in reason  # specific to production trouble, not generic
    assert ENTRY.count("(") == 1 and ENTRY.count(")") == 1  # one parenthetical only
    assert "third time" in reason and "Friday" in reason  # repeat-alert joke stays anchored
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, out)  # atomic: readers never see a half-written entry
    print(ENTRY)


if __name__ == "__main__":
    main()
