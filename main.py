import os

# The Printer's Defence: Exhibit A, the blank page kept on purpose.
ENTRY = "Exhibit A: page 6 said, 'This page intentionally left blank,' so I kept it. At 4:55 that is not a jam; it is the first instruction this office has followed all year."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
