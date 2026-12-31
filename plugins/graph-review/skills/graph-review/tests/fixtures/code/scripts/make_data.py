import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "raw", "input.csv")
OUT = os.path.join(ROOT, "out", "data.json")


def main():
    with open(RAW) as fh:
        rows = fh.read().splitlines()
    with open(OUT, "w") as fh:
        json.dump({"n": len(rows)}, fh)


if __name__ == "__main__":
    main()
