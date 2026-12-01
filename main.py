"""One-star review of Planet Earth (make.fun bounty).

Writes the entry text to /output/entry.txt. Deterministic:
no network, no clock, no randomness, no files outside the repo.
"""

from pathlib import Path

ENTRY = "One star. The planet is 71% water and I still have to buy it in a bottle."


def main() -> None:
    # Overwrite entry.txt only; never delete /output or other files in it.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
