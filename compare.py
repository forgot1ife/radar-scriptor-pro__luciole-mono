"""Image de comparaison du site (site/img/compare.png) : la même ligne de code
en Luciole Mono, Atkinson Hyperlegible Mono et DejaVu Sans Mono, rendue par
Pango à 15 px (11 pt) comme sur un bureau Linux, puis agrandie deux fois
sans lissage. Couleurs de la page : fond (238, 243, 248), encre (16, 35, 63).

    .venv/bin/python compare.py [sortie.png]
"""
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from lib.pango_render import render_pango  # noqa: E402

PX = 15
SCALE = 2
LINE = 'if (l1 == I1 || O0 != 0O) { return "é, è, ç, à ?"; }  // Il1| 0Oo'
FONTS = [
    ("Luciole Mono", os.path.join(HERE, "dist", "LucioleMono-Regular.ttf")),
    ("Atkinson Hyperlegible Mono", os.path.expanduser(
        "~/.local/share/fonts/Unknown Vendor/TrueType/Atkinson Hyperlegible Mono/"
        "Atkinson_Hyperlegible_Mono_Regular.ttf")),
    ("DejaVu Sans Mono", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"),
]
LABEL_FONT = os.path.join(HERE, "sources", "luciole", "Luciole_Regular.ttf")
LABEL_PX = 14
PAGE = (238, 243, 248)
INK = (16, 35, 63)
LEFT = 8                       # marge gauche (px avant agrandissement)
LABEL_GAP = 8                  # entre une étiquette et sa ligne de code
BLOCK_GAP = 12                 # entre deux polices
TOP = BOTTOM = 10


def line_box(font, text, px):
    """Rendu Pango d'une ligne, réduit à sa boîte de ligne (sans la marge)."""
    im = render_pango(font, text, px)
    return im.crop((px, px, im.width - px, im.height - px))


def colorize(gray, ink):
    """Niveaux de gris (noir sur blanc) → encre sur le fond de la page."""
    return Image.merge("RGB", [gray.point([round(p + (i - p) * (255 - v) / 255) for v in range(256)])
                               for p, i in zip(PAGE, ink)])


def main(out_path):
    rows = []
    for name, font in FONTS:
        if not os.path.exists(font):
            sys.exit(f"police absente : {font}")
        rows.append((colorize(line_box(LABEL_FONT, name, LABEL_PX), INK), LABEL_GAP))
        rows.append((colorize(line_box(font, LINE, PX), INK), BLOCK_GAP))
    width = LEFT + max(im.width for im, _ in rows) + LEFT
    height = TOP + sum(im.height + gap for im, gap in rows) - rows[-1][1] + BOTTOM
    page = Image.new("RGB", (width, height), PAGE)
    y = TOP
    for im, gap in rows:
        page.paste(im, (LEFT, y))
        y += im.height + gap
    page = page.resize((width * SCALE, height * SCALE), Image.NEAREST)
    page.save(out_path, optimize=True)
    print(f"{out_path} : {page.width} × {page.height}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "site", "img", "compare.png"))
