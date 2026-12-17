"""Write the works-on-my-machine excuse for the make.fun bounty entry.

Deliberately tiny and deterministic: one line to /output/entry.txt,
creating the output directory if needed. No network, no input, no secrets.
"""

import os

# Revised after a first run (136 chars): swapped the comma for an em dash
# so the confession lands in one breath, and added "just" to make the
# README sound like it is quietly confessing rather than documenting.
EXCUSE = (
    "In my defense, the code imprinted on my laptop like a duckling — "
    "'works on my machine' is just the README admitting it panics around yours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
