import os

LINE = (
    "Sorry, I'm out today \u2014 I sneezed so hard my smartwatch asked if "
    "I'd been in a car crash, and my couch has officially granted me asylum."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
