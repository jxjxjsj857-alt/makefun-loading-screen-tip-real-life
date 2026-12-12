"""Write one loading screen tip for real life to /output/entry.txt."""

import os

TIP = (
    "Tip: the laundry chair is not storage, it is a boss fight "
    "you respawn into every Sunday wearing your one clean shirt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
