import os

LINE = "★★★★☆ Docked a star: the 6:30 shriek wakes my ancestors, then snooze lets me disappoint the whole bloodline nine minutes later."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
