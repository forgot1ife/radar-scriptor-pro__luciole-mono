"""Paramètres de construction de Luciole Mono (réglables)."""
import os

# Graisse construite : LUCIOLE_STYLE=Regular|Bold (le Makefile fait les deux)
# Italic et BoldItalic sont produits par italicize.py à partir des droits ;
# leur STYLE ne sert qu'aux planches (comparaison avec la source).
STYLE = os.environ.get("LUCIOLE_STYLE", "Regular")
SOURCE_FILE = {"BoldItalic": "Bold_Italic"}
# Polices Luciole d'origine (CC-BY 4.0), fournies dans le dépôt
LUCIOLE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sources", "luciole")
ORIGINAL = {s: f"{LUCIOLE_DIR}/Luciole_{SOURCE_FILE.get(s, s)}.ttf"
            for s in ("Regular", "Bold", "Italic", "BoldItalic")}
# Graisses dont la source est fabriquée par make_source.py : (graisse de
# Luciole d'origine, épaississement des traits). Le gras de Luciole Mono est
# un demi-gras : Luciole Bold (fûts 200) remplissait trop la cellule de 620
# (0 bouché, m M W tassés) ; Regular + 44 donne des fûts de 156.
# Le Regular est aminci de REGULAR_DELTA (retours HN : « le Regular ressemble
# à du gras ») : fût / chasse de 0,18 contre 0,13 à 0,15 dans Atkinson
# Hyperlegible Mono, JetBrains Mono, IBM Plex Mono.
REGULAR_DELTA = int(os.environ.get("LUCIOLE_REGULAR_DELTA", -16))
DERIVED = {"Bold": ("Regular", 44)}
if REGULAR_DELTA:
    DERIVED["Regular"] = ("Regular", REGULAR_DELTA)
SOURCE = (os.path.join(os.path.dirname(os.path.abspath(__file__)), "build", f"source-{STYLE}.ttf")
          if STYLE in DERIVED else ORIGINAL.get(STYLE))
CELL = 620
NEAR_TOLERANCE = 0.10
MARGIN = 30                      # approche minimale des glyphes compressés
FAMILY = "Luciole Mono"
# Version de Luciole Mono (nom 5, identifiant unique, head.fontRevision) : la sienne, et non celle
# de Luciole (1.001), recopiée jusqu'ici. Une release GitHub v<X.Y.Z> correspond à « X.YZ0 ».
VERSION = "1.000"
PS_NAME = f"LucioleMono-{STYLE}"
ZERO_WIDTH = ("NULL", ".null")
# Redessinés en coordonnées de cellule par lib/narrow.py (pas de recentrage).
# I, 1, f, t : le dessin de Luciole les distingue déjà, gardés tels quels.
NARROW_REDESIGN = ["i", "j", "l", "r", "dotlessi", "dotlessj"]
# r sans empattement (son pied le rendait lourd en bas) : bras allongé jusqu'à
# R_ARM_END (il paraissait coupé), encoche du haut du bras creusée de
# R_NOTCH × fût (presque absente en gras)
R_ARM_END = 540
R_NOTCH = 0.4
# Chasse optique (retours HN : « no t », « sum », GH, MN, CD). Mesuré contre
# Atkinson Hyperlegible Mono, JetBrains Mono et IBM Plex Mono.
# - capitales larges et m : ils remplissaient la cellule (blanc de 5 % de
#   chaque côté, 10 à 15 % ailleurs) et se touchaient presque. Gardent MARGIN :
#   les capitales obliques (A V W X Y), les ligatures, et O Q (un côté rond
#   paraît plus loin ; O doit rester plus large que 0)
CAP_MARGIN = 60
CAP_EXEMPT = "AVWXYÆŒOQ"
BASE_MARGIN = {"m": 55, "M": 38}   # M : en gras, ses encoches étroites l'empêchent de s'épaissir
# - lettres étroites, élargies (fûts conservés) jusqu'à cette largeur d'encre :
#   20 % de blanc de chaque côté de s et t, contre 11 à 16 % ailleurs
WIDEN = {"s": 430, "t": 420, "f": 430, "c": 440, "z": 430, "a": 450}
# - part du blanc mise à gauche (0,5 = centré) : le côté d'un fût droit
#   paraît plus proche de la lettre voisine que celui d'une panse ou d'une
#   branche ouverte (moyenne des trois polices de référence, adoucie)
OPTICAL = {"b": 0.57, "p": 0.57, "k": 0.68, "d": 0.43, "q": 0.43,
           "t": 0.42, "B": 0.58, "D": 0.55, "E": 0.56, "F": 0.57, "K": 0.68,
           "L": 0.68, "P": 0.62, "R": 0.62, "J": 0.36}
# Ç ç Ş ş : cédille de Luciole, soudée, allongée jusqu'à CEDILLA_DEPTH (−179
# d'origine : courte et presque horizontale, elle se confondait avec le bas
# de la lettre en petite taille)
CEDILLA_DEPTH = int(os.environ.get("LUCIOLE_CEDILLA_DEPTH", -235))
STAGE1 = f"build/stage1-{STYLE}.ttf"
CONDENSE_EXTEND = ["m"]          # glyphes à fûts verticaux purs
EMBOLDEN = 1.0                   # part de l'amincissement horizontal compensée
MIN_GAP = 0.2                    # espace intérieur minimal après épaississement (× fût)
MIN_CONDENSE = 0.3               # en dessous, condenseExtend écrase les contreformes
ZERO_INK = 0.86                  # largeur d'encre des zéros (× place), plus étroits que O
ZERO_EMBOLDEN = EMBOLDEN         # réépaississement des zéros comprimés (remplace EMBOLDEN)
I_INK = 1.0                      # largeur d'encre de I (× place)

# Réglages propres à une graisse : en gras, I et 0 remplissent la cellule
# comme 1 et O ; on les resserre pour garder les différences de silhouette.
# Le 0 gras, comprimé puis réépaissi en plein, avait une barre soudée aux
# parois (zéro bouché à mi-hauteur) : on le réépaissit deux fois moins.
STYLE_OVERRIDES = {"Bold": {"ZERO_INK": 0.83, "I_INK": 0.8, "ZERO_EMBOLDEN": 0.5,
                            "SIDE_ACCENT": {"dcaron": (0.5, 25, 830)}}}
GAP_PERCENTILE = 0.75            # espace intérieur pris en compte (formes en coin : w, v)
VISIBLE_GAP = 17                 # espace blanc encore visible (unités)
SEPARATION = 25                  # blanc minimal entre deux morceaux d'encre (points, chevrons)
SIDE_ACCENT_AREA = 0.35          # accent latéral (ď, ŉ) : boîte < 35 % de celle de la lettre
SIDE_MIN_SCALE = 0.6             # réduction maximale d'un accent latéral
# ď : (réduction du caron, blanc entre d et caron, haut du caron). Avec le
# réglage commun (caron × 0,83, blanc 60, haut 905), le d était comprimé à
# 0,83 (0,71 en gras) et le caron, haut et détaché, se lisait comme d'.
# Caron réduit, collé à 25, descendu à 830 (39 au-dessus de la hampe) ;
# en gras × 0,5 (STYLE_OVERRIDES), son caron épais écrasant sinon le d.
SIDE_ACCENT = {"dcaron": (0.6, 25, 830)}
KEEP_GAPS = 0.6                  # part des espaces visibles gardés à l'épaississement
                                 # (tests : 0,5 ; sans cela le M gras se bouche)

# Italiques : nom PostScript → (droit d'origine, nom de style)
ITALICS = {"Italic": ("Regular", "Italic"), "BoldItalic": ("Bold", "Bold Italic")}
SLANT = 15                       # degrés, comme Luciole Italic
SLANT_Y0 = 385                   # hauteur fixe de l'inclinaison (n : 90 → −13 dans Luciole)

globals().update(STYLE_OVERRIDES.get(STYLE, {}))   # en dernier
if os.environ.get("LUCIOLE_DCARON"):                # essais : "échelle,blanc,haut"
    SIDE_ACCENT = {"dcaron": tuple(float(v) for v in os.environ["LUCIOLE_DCARON"].split(","))}
