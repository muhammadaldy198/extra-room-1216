"""Extra Room: write the one-liner to /output/entry.txt."""

LINE = (
    "I hired a cleaner for two hours, and she found a room "
    "I don't remember renting."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
