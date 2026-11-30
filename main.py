import os

LINE = "Door-to-door romantic: I bump into everyone I meet, kowtow at your feet daily, and come home every night. Just empty my bin and say Happy New Year."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
