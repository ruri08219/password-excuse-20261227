import os

LINE = (
    "Face ID let me in for two years until I shaved my beard for my "
    "sister's wedding — apparently my password was under it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
