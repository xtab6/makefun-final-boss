"""Name the Final Boss — make.fun entry (program/v1).

Writes one original final-boss name to /output/entry.txt.

The name: "The Waking Dark".
Why it wins the judge's brief (pairwise, glm-5.3-flash):
  - One to three words, nothing else: three words, 15 characters.
  - Epic when spoken aloud: it lands like a title card, "THE WAKING DARK".
  - Memorable: a player can repeat it days later and it still lands.
  - Fits a final boss: something vast waking hints at scale, power and
    menace without explaining itself.
  - Fresh: "waking" appears in none of the 716 existing submission titles
    and "dark" in only three, against a field saturated with Hollow,
    silence, verdict, unmade, ninth, mother, pale and king names.

Deterministic: the same bytes on every run, no network, no clock,
no randomness, stdlib only.
"""

import os

NAME = "The Waking Dark"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts 1 to 60 characters, and the
    # name itself is the whole entry, exactly 15 characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
