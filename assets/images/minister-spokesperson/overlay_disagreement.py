"""Draw the exact edges of 04-disagreement over the generated art (04-disagreement.base.jpg)."""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

D = Path(__file__).parent
TEAL, AMBER = (84, 209, 198), (240, 169, 74)
img = Image.open(D / "04-disagreement.base.jpg").convert("RGB")
# clear the generated arrow: stretch a clean strip from its left over it
strip = img.crop((1140, 1071, 1180, 1219)).resize((232, 148))
img.paste(strip, (1260, 1071))
# teal residue on the lectern's bottom edge and the panel's top edge: copy the clean edge beside it
for top, bottom in ((1060, 1071), (1208, 1236)):
    img.paste(img.crop((1270, top, 1340, bottom)), (1340, top))
    img.paste(img.crop((1270, top, 1340, bottom)), (1400, top))
layer = Image.new("RGB", img.size)
d = ImageDraw.Draw(layer)
for x in (1290, 1462):
    d.line([(x, 1073), (x, 1150)], fill=TEAL, width=9)
    d.polygon([(x - 22, 1142), (x + 22, 1142), (x, 1172)], fill=TEAL)
d.line([(540, 1216), (540, 1186), (2212, 1186), (2212, 1216)], fill=AMBER, width=6, joint="curve")
glow = layer.filter(ImageFilter.GaussianBlur(14))
img = ImageChops.lighter(ImageChops.screen(img, glow), layer)
img.save(D / "04-disagreement.jpg", quality=92)
