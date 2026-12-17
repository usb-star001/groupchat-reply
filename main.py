"""Write the group-chat reply entry to /output/entry.txt."""

import os

LINE = (
    "Final count: 214 messages, 3 typing, 0 convinced. "
    "Grandma rules 6-5: her house Saturday six, bring pie, appeals go to the gravy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
