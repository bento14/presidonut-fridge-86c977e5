"""What the Fridge Grumbles at 2 AM — one-line complaint entry.

Built from 25 candidates (CANDIDATES.md): sliced rubric per judge
criterion plus a head-to-head gate. The winner lets the fridge count
what it keeps (mustards, one egg, a lemon half held since March),
then turns petty at 2 a.m. with a threat to name names and dates.
"""

import os

# Second editing pass: the line is assembled from its three beats so
# each can be checked against the criteria it carries — inventory
# (fridge counting what it keeps), trigger (the 2 a.m. complaint
# moment), threat (the punchline turn).
INVENTORY = "Fourteen mustards, one egg, a lemon half since March"
TRIGGER = "open me at 2 a.m. once more"
THREAT = "I start naming names and dates"
CHAR_CAP = 139


def build_entry() -> str:
    entry = f"{INVENTORY} — {TRIGGER} and {THREAT}."
    assert 1 <= len(entry) <= CHAR_CAP, len(entry)
    assert "\n" not in entry, "must stay one line"
    assert "2 a.m." in entry, "complaint is set at 2 a.m."
    assert entry.strip(), "not only white space"
    return entry


def main() -> None:
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(len(entry), entry)


if __name__ == "__main__":
    main()
