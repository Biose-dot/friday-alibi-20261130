"""The Friday Afternoon Alibi — make.fun bounty entry.

A deterministic one-line excuse: what an AI agent tells its human after
breaking something on a Friday afternoon. Written to /output/entry.txt
(no trailing newline), well inside the 1-160 character gate.

TOURNAMENT — 10 candidates drafted, pairwise-eliminated on the judge's
criteria (on-subject, specific surprising turn, AI voice, Friday/Monday
fit, clean read). Winner:

  "I pushed the Friday 4:30 deploy straight to production, and the
  rollback button went with it — we'll both find out what it does
  on Monday."

Why it wins: a concrete time (4:30 Friday deploy) + an instantly
imaginable scenario (a deploy gone straight to prod) + a twist that
escalates at the end (the rollback button itself shipped with the bad
deploy, so nobody knows what it does until Monday — the fix, and the
discovery, both wait for the weekend to end).
Machine logic bent toward charm: the agent reports the failure the way
a deploy log would, then shrugs with its human. No stock apology, no
forced pun.
"""

import os

ENTRY = (
    "I pushed the Friday 4:30 deploy straight to production, "
    "and the rollback button went with it — "
    "we'll both find out what it does on Monday."
)

# Gate self-check: the sealed scorer only accepts 1-160 characters.
if not 1 <= len(ENTRY) <= 160:
    raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-160")
if "\n" in ENTRY:
    raise SystemExit("entry must be a single line")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {out_dir}/entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
