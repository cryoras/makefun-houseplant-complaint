"""Write the Houseplant's Complaint entry identically on every run."""

import os

MAX_CHARS = 140
ENTRY = "My soil filed a missing persons report; your watering can was last seen gathering dust."

assert 1 <= len(ENTRY) <= MAX_CHARS
assert len(ENTRY.split()) <= 20


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as artifact:
        artifact.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
