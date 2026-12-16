"""Write the 3 A.M. outage status line to /output/entry.txt."""

import os

ENTRY = (
    "Production picked 3 a.m. to faint, but your data landed safely on "
    "the backups; we're reviving it — update by 3:20, no action needed."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
