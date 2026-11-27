#!/usr/bin/env python3
"""PNG原本を幅1000pxのJPGにする。 usage: to_jpg.py SRC_DIR OUT_DIR [--width 1000]
ついでに全ページを縦につないだプレビュー（OUT_DIR/../preview_all.jpg, 幅420px）も作る。"""
import sys, pathlib
from PIL import Image
args = [a for a in sys.argv[1:] if not a.startswith("--")]
w = int(sys.argv[sys.argv.index("--width")+1]) if "--width" in sys.argv else 1000
if len(args) < 2: sys.exit(__doc__)
src, out = pathlib.Path(args[0]), pathlib.Path(args[1]); out.mkdir(parents=True, exist_ok=True)
for p in sorted(src.glob("*.png")):
    im = Image.open(p).convert("RGB")
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(out / (p.stem + ".jpg"), quality=85, optimize=True); print(out / (p.stem + ".jpg"))
# preview: 00_fv, m*, e* の順
order = sorted(out.glob("*.jpg"), key=lambda p: (p.stem[0] != "0", p.stem[0] != "m", p.stem))
if order:
    pw = 420; ims = [Image.open(p).resize((pw, round(Image.open(p).height*pw/Image.open(p).width))) for p in order]
    canvas = Image.new("RGB", (pw, sum(i.height for i in ims)), "white"); y = 0
    for i in ims: canvas.paste(i, (0, y)); y += i.height
    canvas.save(out.parent / "preview_all.jpg", quality=80); print(out.parent / "preview_all.jpg")
