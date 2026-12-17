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
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
