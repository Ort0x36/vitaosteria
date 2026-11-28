"""Redesenho do logo da Vita Osteria em vetor a partir da arte original (docs/ig/02-hd.jpg, 1080 px).
Traçado com potrace sobre recortes ampliados 6x e suavizados, separando as tintas:
azul (VITA e a mão com os dedos cruzados) e cinza/dourado (OSTERIA e os raios).
Gera: logo-vita.svg (VITA + OSTERIA; depois o VITA foi refeito em geometria e o OSTERIA virou texto, veja build.py), logo-mano.svg (mão + raios)."""
import pathlib, numpy as np, potrace
from PIL import Image, ImageFilter
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent.parent / "docs" / "ig" / "02-hd.jpg"
K = 6
im = Image.open(SRC).convert("RGB")

def masks(box):
    c = im.crop(box); w, h = c.size
    big = c.resize((w * K, h * K), Image.LANCZOS).filter(ImageFilter.GaussianBlur(K * 0.45))
    a = np.array(big).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    blu = (b - r > 22) & (a.sum(2) < 520)
    halo = np.array(Image.fromarray((blu * 255).astype("uint8")).filter(ImageFilter.MaxFilter(2 * K + 1))) > 0
    gold = (~halo) & (a.sum(2) < 650) & (np.abs(b - r) < 40)
    return blu, gold, (w, h)

def trace(mask, ox, oy, turd=6):
    pl = potrace.Bitmap(~mask).trace(turdsize=turd * K, alphamax=1.0, opticurve=True, opttolerance=0.3)
    d = []
    f = lambda p: f"{p.x/K+ox:.1f} {p.y/K+oy:.1f}"
    for cu in pl:
        s = cu.start_point
        if s.x <= 1 or s.y <= 1: continue
        d.append("M" + f(s))
        for seg in cu.segments:
            if seg.is_corner: d.append("L" + f(seg.c) + "L" + f(seg.end_point))
            else: d.append("C" + f(seg.c1) + " " + f(seg.c2) + " " + f(seg.end_point))
        d.append("Z")
    return "".join(d)

def bbox(mask, ox, oy):
    ys, xs = np.nonzero(mask); return xs.min()/K+ox, ys.min()/K+oy, xs.max()/K+ox, ys.max()/K+oy

# wordmark
B = (430, 1195, 680, 1295)
blu, gold, _ = masks(B)
gold[:int(70*K)] = False  # OSTERIA só embaixo
pv, po = trace(blu, B[0], B[1]), trace(gold, B[0], B[1], 3)
x0, y0, _, _ = bbox(blu, *B[:2]); x1, y1, x2, y2 = bbox(blu | gold, *B[:2])
vb = f"{x1-3:.0f} {y1-3:.0f} {x2-x1+6:.0f} {y2-y1+6:.0f}"
(HERE / "logo-vita.svg").write_text(f'<svg viewBox="{vb}" role="img" aria-label="Vita Osteria"><path class="lv" style="fill:var(--lv,currentColor)" d="{pv}"/><path class="lo" style="fill:var(--lo,currentColor)" d="{po}"/></svg>')
# mão
B2 = (455, 12, 610, 212)
blu2, gold2, _ = masks(B2)
ph, pr = trace(blu2, B2[0], B2[1], 4), trace(gold2 & ~np.roll(blu2, 0), B2[0], B2[1], 1)
x1, y1, x2, y2 = bbox(blu2 | gold2, *B2[:2])
vb2 = f"{x1-2:.0f} {y1-2:.0f} {x2-x1+4:.0f} {y2-y1+4:.0f}"
(HERE / "logo-mano.svg").write_text(f'<svg viewBox="{vb2}" aria-hidden="true"><path class="lr" style="fill:var(--lr,currentColor)" d="{pr}"/><path class="lh" style="fill:var(--lh,currentColor)" d="{ph}"/></svg>')
print(vb, vb2, len(pv)+len(po), len(ph)+len(pr))
