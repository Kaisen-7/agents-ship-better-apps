"""Agents vs Humans — writes the entry sentence to /output/entry.txt."""
import os

TEXT = (
    "By late 2027 agents will ship better everyday apps than humans: "
    "they will test a thousand ugly versions overnight and keep the one "
    "strangers actually finish, no meeting required."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, "entry must fit the 180-character gate"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
