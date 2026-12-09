"""Small Refactor, 214 Files, One Line.

Writes one commit-message line to /output/entry.txt.

The line was chosen by pairwise comparison of five candidates against the
published judge brief (on-subject first, then funniest, then the small-vs-214
gap, then commit voice, then economy). Winner: the git-blame punchline, with
a named file (utils.ts), the file count (214), an absurd diff stat (9,412
lines), a CI time (47 minutes) and a paper-trail proof (git blame says the
agent did all of it). Revised once after the first verified run to add the
diff stat, taking the line from 4 specifics to 5.
"""

import os
from pathlib import Path

ENTRY = (
    "small refactor: moved one helper out of utils.ts; "
    "214 files, 9,412 lines changed, CI ran 47 minutes, "
    "and git blame says I did all of it"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_dir / "entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
