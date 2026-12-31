"""The code kept beside the channel's pictures still makes those pictures."""
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

ART = Path(__file__).resolve().parents[2] / "assets" / "art"
KEPT = sorted(p.name for p in ART.glob("*.png"))


@pytest.fixture(scope="module")
def made(tmp_path_factory):
    out = tmp_path_factory.mktemp("art")
    for script in ("draw.py", "slips.py", "cut_owl.py"):
        subprocess.run([sys.executable, str(ART / "make" / script), str(out)], check=True, cwd=out)
    return out


def test_every_kept_picture_has_its_code(made):
    assert KEPT and set(KEPT) <= {p.name for p in made.glob("*.png")}


@pytest.mark.parametrize("name", KEPT)
def test_the_code_makes_the_kept_picture(made, name):
    """Another Pillow may smooth an edge differently, so edge pixels may differ; a size, a shape or the shade of a filled area may not."""
    new, kept = (np.asarray(Image.open(folder / name).convert("RGBA")).astype(int) for folder in (made, ART))
    assert new.shape == kept.shape
    off = np.abs(new - kept).max(axis=2)
    assert (off > 24).mean() < 0.005 and (off > 2).mean() < 0.05
