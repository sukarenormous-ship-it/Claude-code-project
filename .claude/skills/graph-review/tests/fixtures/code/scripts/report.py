import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    with open(os.path.join(ROOT, "out", "data.json")) as fh:
        data = json.load(fh)
    with open(os.path.join(ROOT, "out", "report.json"), "w") as fh:
        json.dump({"rows": data["n"]}, fh)


if __name__ == "__main__":
    main()
