#!/usr/bin/env python3
# Funniest Error Message entry: writes the one-line error to /output/entry.txt. Stdlib only.
import os

LINE = "Error 404: matching sock not found; the dryer insists it returned everything, which is exactly what a thief would say."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
