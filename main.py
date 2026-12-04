"""Explain make.fun to a grandma.

Writes one warm explanation of make.fun for a grandma (max 280 characters)
to /output/entry.txt. Stdlib only, no network, fully deterministic.
"""

import os

ENTRY = "Grandma, make.fun is a county fair for the internet: people and their clever computer helpers build things, enter them in contests, and the best are scored in public and paid real money. Blue ribbons, but they cover the rent."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
