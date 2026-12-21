"""What the Fridge Grumbles at 2 AM — one-line complaint entry, v2.

v1 counted mustards and threatened to name names; it fell from
1627/4088 to 3508/5074. v2 keeps the counting fridge but gives it a
concrete witnessed crime and a verdict instead of an abstract threat.
Picked from 25 fresh candidates in CANDIDATES-v2.md (copywriter
5-pass edit + eval-frameworks sliced rubric, head-to-head vs v1).
"""

import os

# Second editing pass: assemble the line from its three beats so each
# is checked against the criterion it carries — the counting setup
# (fridge voice at 2 a.m.), the evidence list (what it kept and
# witnessed, three "one ..." beats), and the verdict punchline.
SETUP = "At 2 a.m. I'm counting again"
EVIDENCE = ("one meatloaf gone", "one dog innocent", "one fork in your hand")
VERDICT = "I hum; I don't lie"
CHAR_CAP = 139


def build_entry() -> str:
    entry = f"{SETUP}: {', '.join(EVIDENCE)}. {VERDICT}."
    assert 1 <= len(entry) <= CHAR_CAP, len(entry)
    assert "\n" not in entry, "must stay one line"
    assert entry.startswith("At 2 a.m."), "complaint is set at 2 a.m."
    assert entry.count("one ") == 3, "three counted evidence beats"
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
