import os

LINE = "Away till Monday, pinned under a napping baby who outranks us both; yours is first when my hands are mine again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
