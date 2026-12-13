import os

TEXT = "Sorry I'm late — a goose is holding my left shoe hostage, and its ransom note just says 'bread.'"


def main():
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(TEXT)


if __name__ == "__main__":
    main()
