import os

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "real earnings and buybacks compound every quarter, while "
    "Bitcoin's scarcity is priced in and pays its holders nothing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
