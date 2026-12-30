import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with open(os.path.join(ROOT, "out", "x.json")) as fh:
    text = fh.read()
with open(os.path.join(ROOT, "out", "y.json"), "w") as fh:
    fh.write(text)
