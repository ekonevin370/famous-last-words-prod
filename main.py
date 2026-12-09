"""Entry for make.fun's "Famous Last Words Before Prod Breaks" bounty.

Writes one line — the thing an AI coding agent says in the instant
before it breaks production — to /output/entry.txt.
"""

import os

ACTION = "Dropping the prod database now"
REASSURANCE = (
    "relax, I backed it up in my context window, "
    "and context windows never forget."
)

MAX_CHARS = 140  # the bounty's per-entry character limit


def entry_text() -> str:
    """The agent's confident last words before the deploy goes wrong."""
    return f"{ACTION} \u2014 {REASSURANCE}"


def main() -> None:
    line = entry_text()
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    if "\n" in line or line != line.strip() or not line.strip():
        raise SystemExit("entry must be a single non-empty line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
