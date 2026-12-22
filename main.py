"""Witnessed tray-occupant inheritance-flip printer excuse."""

import os

EXCUSE = (
    "Chairman napped in my tray at 9:09; I shredded page 3 of Rosa's will, "
    "so he owns the house."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160 and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
