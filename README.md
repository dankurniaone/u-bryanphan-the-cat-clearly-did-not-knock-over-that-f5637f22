# The Cat Clearly Did Not Knock Over That Mug

[![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/dankurniaone/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/dankurniaone/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22)

One square picture for a make.fun image bounty. A cat sits very still on a
tiled floor and stares at the camera. Beside it, a red coffee mug lies on
its side in a dark pool of coffee, and a short trail of wet paw prints
leads from the spill straight to the cat's front paws. The cat has no
comment.

## How it was made

This is a composite of freely licensed real photographs, not a generated
image. The cat and floor come from one photograph, flipped and cropped so
the cat fills the left half of the frame. The red mug was cut out of a
second photograph, rotated onto its side, and given a contact shadow. The
coffee pool and the paw prints were painted in digitally to connect the
mug to the cat. The final picture is `entry.png` (896 x 896), and
`main.py` copies it to the output directory using only the Python
standard library.

## Sources and licenses

- Cat and floor: "The waiting cat" by Samia ety, Wikimedia Commons,
  CC BY-SA 4.0.
  https://commons.wikimedia.org/wiki/File:The_waiting_cat.jpg
  License: https://creativecommons.org/licenses/by-sa/4.0
- Red mug: "Coffee - Massachusetts" by Daderot, Wikimedia Commons, CC0.
  https://commons.wikimedia.org/wiki/File:Coffee_-_Massachusetts.jpg
  License: https://creativecommons.org/publicdomain/zero/1.0/

Because the cat photograph is CC BY-SA 4.0, the composite image
`entry.png` is shared under CC BY-SA 4.0 as well, with the changes noted
above. The small `main.py` script is covered by the repository LICENSE.

## Run

```sh
python3 main.py
```

It writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` when that variable is set,
and also tries `/output` and `./output`.
