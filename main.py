"""Write the router's one-line excuse for dropping the connection."""

import os

EXCUSE = (
    "You hid me behind the fish tank, aimed both antennas at the wall, "
    "then acted betrayed when your video call started learning to swim."
)


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters, not only white space.
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
