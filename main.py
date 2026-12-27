"""The Snooze Treaty: a one-line excuse, settled out of court at 7:58."""

import os

LINE = (
    "I negotiated one snooze with my alarm at 6:45; it brought a lawyer, "
    "and by 7:58 we had settled on me being late and it keeping the weekends."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
