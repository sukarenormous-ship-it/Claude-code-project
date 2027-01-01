"""The glass of the drinks stall, in the line and colours of the channel's own pictures (the skill's assets/art/make/draw.py).

    python3 external/make_smoothie.py        from the episode folder; writes external/smoothie.png
"""
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / ".claude/skills/codecraft-video-quant/assets/art/make"))
sys.argv = [sys.argv[0], tempfile.mkdtemp()]            # draw.py draws its own pictures when it is loaded: not into the skill
from draw import BLUE, INK, PALE, RED, WHITE, Pic, ell, rr  # noqa: E402

p = Pic()
p.line([(222, 150), (262, 22), (312, 22)], INK, 30)                                   # the straw
p.line([(222, 150), (262, 22), (312, 22)], RED, 13)
p.shape([(104, 142), (296, 142), (268, 378), (132, 378)], PALE, 0)                    # the glass
p.shape([(110, 190), (290, 190), (268, 374), (132, 374)], "#FDBA74", 14, w=0)         # what is in it
p.line([(104, 142), (296, 142), (268, 378), (132, 378)], close=True)
p.shape(ell(200, 142, 112, 66, 180, 360) + [(312, 142), (88, 142)], WHITE, 10)        # the foam
p.shape(rr(84, 132, 316, 160, 14), BLUE, 0)
for x, y in ((166, 250), (222, 292), (186, 332), (240, 236)):
    p.shape(ell(x, y, 9), WHITE, 0, w=0)
p.done().save(HERE / "smoothie.png")
