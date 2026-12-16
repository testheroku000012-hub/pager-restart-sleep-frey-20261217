"""Write the 3 A.M. outage status line to /output/entry.txt."""

import os

ENTRY = (
    "3 a.m.: production is down, our pager earned its keep, and the only "
    "restart you need is sleep — engineers are on it, update by 3:20."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
