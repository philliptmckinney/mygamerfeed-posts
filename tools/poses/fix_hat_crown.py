"""Rebuild the hat crown that is cropped flat at the top of the mascot poses.
Reads the outline at the first opaque row and continues it upward as a dome
(white sticker border, dark ink line, cream crown), then pads the image on top."""
import sys, numpy as np
from PIL import Image, ImageDraw

CREAM = (249, 241, 224)

def fix(src, dst, ss=4):
    im = Image.open(src).convert("RGBA"); a = np.array(im)
    top = next(r for r in range(a.shape[0]) if (a[r, :, 3] > 128).sum() > 2)
    row = a[top]; op = row[:, 3] > 128
    xs = np.where(op)[0]; L, R = float(xs.min()), float(xs.max())
    dk = np.where(op & (row[:, :3].max(1) < 100))[0]
    cx = (L + R) / 2; aw = (R - L) / 2
    h = max(7.0, aw * 0.30)
    layers = [(aw, h, (252, 252, 252))]
    if len(dk):
        dl, dr = float(dk.min()), float(dk.max())
        b = min(dl - L, R - dr); ad = aw - b
        layers.append((ad, h - b, tuple(int(v) for v in np.median(row[dk, :3], 0))))
        left = dk[dk < cx]; right = dk[dk > cx]
        if len(left) and len(right):
            ink = ((left.max() - left.min()) + (right.max() - right.min())) / 2 + 1
            if right.min() - left.max() > 12:
                layers.append((ad - ink, h - b - ink, CREAM))
    pad = int(np.ceil(h)) + 3
    W, H = im.width, im.height + pad
    lay = Image.new("RGBA", (W * ss, (pad + top + 2) * ss), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    cy = (pad + top + 2) * ss
    for ax, ay, col in layers:
        if ax <= 0 or ay <= 0: continue
        d.ellipse(((cx - ax) * ss, cy - ay * ss, (cx + ax) * ss, cy + ay * ss), fill=col + (255,))
    lay = lay.resize((W, pad + top + 2), Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(lay.crop((0, 0, W, pad + top)), (0, 0))
    canvas.alpha_composite(im, (0, pad))
    canvas.save(dst)
    return pad, len(layers)

if __name__ == "__main__":
    for s in sys.argv[1:]:
        print(s, fix(s, s.replace("_cutout.png", "_cutout_fixed.png")))
