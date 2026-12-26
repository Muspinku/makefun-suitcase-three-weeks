"""One Line From Your Suitcase After the Trip — make.fun entry.

Writes the single entry line to /output/entry.txt (UTF-8, 1-160 chars).
"""
import os

ENTRY = 'You packed for three weeks, traveled for four days, and still made me carry your regrets.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
