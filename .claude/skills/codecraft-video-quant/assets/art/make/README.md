# How the channel's pictures were made

The PNGs one folder up are what the toolkit uses. This folder is how to make them again, or one more in the same hand.
Nothing here is run by `cc`.

| File | Makes | Run |
|---|---|---|
| `draw.py` | `box`, `coin`, `dice`, `hourglass`, `magnifier`, `scales`, `shield`, `warning` | `python3 draw.py <folder>` |
| `slips.py` | `slips` | `python3 slips.py <folder>` |
| `cut_owl.py` | `owl-explain`, `owl-ok`, `owl-think`, `owl-warn`, from the pictures in `owl/` | `python3 cut_owl.py <folder>` |
| `owl/*.jpg` | The channel owner's own pictures of the mascot, one per pose, as received (the owl in them about 440 px tall) | |
| `owl/Quant_Owl_Mascot_Prompts.md` | The owner's character sheet: what must never change about the owl, and the words to ask for a new pose | |

Each script writes into the folder it is given, never into `assets/art/`. On the machine these were made on, all 13 come out
equal to the kept PNGs pixel for pixel; `scripts/tests/test_art_make.py` draws them again and compares on every test run. To add a picture: draw it here, look at it, copy the PNG up, and name it in
`references/visual-system.md`.

The owl is never redrawn or changed by code: a new pose is a new picture from the owner. The pictures are small, so the owl is shown
at the size it has now; a larger owl needs larger source pictures.
