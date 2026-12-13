"""One-line entry: a wallet's Yelp review of its owner."""

import os

LINE = "★★☆☆☆ He bought a coin at 2 a.m. because a stranger typed 'trust me,' still pays for a meditation app he only opens to feel guilty, and calls me the problem."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
