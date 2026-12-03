"""One-Line Office Joke Laugh-Off entry (variant 3).

Writes a single original one-line joke about office life to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
Pure stdlib, deterministic, no network.

The joke: first-person deadpan confession built on one counted detail
(40 minutes of traffic) and a single contradiction as the punchline:
driving in to the office to sit in a meeting about working from home.
No quoted title, no second-person address, no anecdote that escalates
over days, so it reads nothing like variant 1 (badge tailgating) or
variant 2 (calendar focus time). The irony lands on its own; nothing
after it explains the punchline.
"""

import os

JOKE = (
    "I drive 40 minutes through traffic every morning to sit in a "
    "meeting about working from home."
)


def main() -> None:
    # Enforce the kit gate inside the program itself: the sealed scorer
    # only accepts UTF-8 text of 1 to 200 characters, not only whitespace.
    # Fail loudly instead of silently writing an entry that cannot be judged.
    if not JOKE.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(JOKE) > 200:
        raise SystemExit(f"entry is {len(JOKE)} characters, over the 200 limit")
    if "\n" in JOKE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
