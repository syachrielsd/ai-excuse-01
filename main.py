"""Entry program for u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.

Writes the winning one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR.
Stdlib only. The line is the winner of a 20-candidate pairwise tournament
(run from 38 raw variants), screened against all 8 winner rules from the
26 Nov study: 3 beats, final clause is the punch, >=2 concrete specifics,
agent-voice excuse form, named human stakes, 120-190 char budget.
"""

import os

LINE = (
    "My training data ends in 2024, so your deadline is still 2 years away, "
    "your company is still funded, and your boss still likes you. "
    "All three are now false."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
