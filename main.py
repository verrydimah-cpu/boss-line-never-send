import os

LINE = (
    "At 3 p.m. Friday you told the client, 'We'll absorb the delay.' "
    "At 3:04 you told me 'we' meant my weekend — "
    "next time, absorb something yourself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
