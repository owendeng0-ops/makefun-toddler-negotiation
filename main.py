"""Toddler's One-Line Negotiation — one-line entry for make.fun.

The bounty asks for a single funny line, at most 120 characters, that a
toddler says while negotiating bedtime, vegetables, or one more story
with a parent. Most entries will plead for five more minutes; this one
closes a deal instead. The broccoli is a tree (that is what it is, at
toddler scale), the parent is heavy machinery, and the contract has a
clause no adult can argue with: forklifts don't walk. The joke is the
logic — airtight, self-serving, and delivered like a union rep who has
done this negotiation before.

Run locally the same way the grader does:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import pathlib

# The line itself, 89 characters against the bounty's 120-character
# gate. Counted again in check() below so a careless future edit fails
# loudly here instead of silently in the sandbox.
LINE = (
    "Deal: I eat the broccoli tree, you forklift me to bed. "
    "No walking - forklifts don't walk."
)

GATE_MIN = 1
GATE_MAX = 120


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise with the reason."""
    text = line.strip()
    if not text:
        raise ValueError("entry is only white space")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(text)} characters; gate allows "
            f"{GATE_MIN} to {GATE_MAX}"
        )
    # One line means one line: a stray newline would still pass the
    # gate, but it would read as two jokes and land half as well.
    if "\n" in text:
        raise ValueError("entry must stay on a single line")
    # The forklift clause is the whole negotiation. If a future edit
    # drops it, what is left is a child asking to be carried, which
    # is not a joke, it is just Tuesday.
    assert "forklifts don't walk" in text, "the clause is load-bearing"
    assert "broccoli tree" in text, "the tree is the toddler's price"
    # Shorter wins exact ties on this bounty, so guard the length we
    # actually settled on: padding this line would only cost places.
    assert len(text) == 89, f"line drifted to {len(text)} characters"
    return text


def main() -> None:
    text = check(LINE)
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # chmod after writing: the grader reads outputs as another user,
    # and a private file mode would fail the run even though we
    # wrote it fine.
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"wrote {len(text)} characters to {target}: {text}")


if __name__ == "__main__":
    main()
