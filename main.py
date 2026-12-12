import os

LINE = (
    "It works on my machine — mine has the undocumented env var, a cache "
    "from March, and a timezone that lies to the database; yours had the "
    "nerve to click twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
