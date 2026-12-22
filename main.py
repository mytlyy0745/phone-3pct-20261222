import os

LINE = "I'm at 3%, so my dying words: you checked if they texted back 38 times today — the answer is still no."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
