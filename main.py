import os

LINE = "Per my last email — the one you forwarded back to me at 2am asking 'thoughts?' — my thoughts were in it. All fourteen. In bold. Under the heading 'My Thoughts.'"


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
