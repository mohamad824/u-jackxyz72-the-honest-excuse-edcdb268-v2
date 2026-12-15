import os

LINE = (
    "Sorry — I finished the easy 80% on Monday, then avoided the one "
    "awkward 'quick question?' email that would unlock the rest until "
    "avoiding it became my full-time job."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
