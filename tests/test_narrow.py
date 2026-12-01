import pytest

import config
from conftest import DIST
from render import render


@pytest.mark.parametrize("ch", list("iljrftI1"))
def test_narrow_letters_fill_cell(font, ch):
    """Les lettres étroites occupent plus de 55 % de la cellule (moins ce
    qu'un Regular aminci perd sur ses traits)."""
    g = font["glyf"][font.getBestCmap()[ord(ch)]]
    thinned = -min(config.DERIVED.get(config.STYLE, ("", 0))[1], 0)
    assert g.xMax - g.xMin >= 0.55 * config.CELL - thinned


@pytest.mark.parametrize("a,b", [("l", "1"), ("l", "I"), ("I", "1"), ("l", "|"),
                                 ("I", "|"), ("0", "O"), ("0", "o")])
def test_confusables_differ(a, b):
    ia, ib = render(DIST, a, 32).tobytes(), render(DIST, b, 32).tobytes()
    diff = sum(abs(p - q) > 128 for p, q in zip(ia, ib))
    ink = min(sum(p < 128 for p in ia), sum(p < 128 for p in ib))
    assert diff >= 0.25 * ink


def test_zero_is_slashed(font, source):
    assert font["glyf"]["zero"].numberOfContours == \
        source["glyf"]["zero.slash"].numberOfContours


def test_zero_narrower_than_O(font):
    """Le 0 est nettement plus étroit que le O (comme les autres chiffres) :
    la barre n'est plus le seul indice qui les distingue."""
    glyf = font["glyf"]
    width = lambda n: glyf[n].xMax - glyf[n].xMin
    assert width("zero") <= 0.9 * width("O")


def test_zero_slash_clear_of_walls(font):
    """À mi-hauteur des capitales, le 0 se lit paroi | barre | paroi : en gras,
    la barre se soudait aux parois et bouchait le zéro (une seule tache)."""
    from render import ink_runs
    assert len(ink_runs(DIST, "0", font["glyf"]["H"].yMax // 2)) == 3



def _r_points(ttfont):
    from lib.accents import glyph_contours
    return [p for c in glyph_contours(ttfont, "r") for p in c]


def _r_notch_depth(ttfont):
    """Profondeur de l'encoche : du haut du fût au point où le haut du bras
    quitte le bord droit du fût."""
    pts = _r_points(ttfont)
    right = max(x for x, y in pts if y == 0)          # bas droit du fût
    top = max(y for x, y in pts if x == right)
    return top - max(y for x, y in pts if abs(x - right) <= 8 and y < top - 1)


def test_r_has_no_foot(font, source):
    """r sans empattement : au pied, l'encre a la largeur du fût (le pied
    rendait la lettre lourde en bas, retour Hacker News)."""
    from lib.geometry import measure
    xs = [x for x, y in _r_points(font) if y == 0]
    assert abs((max(xs) - min(xs)) - measure(source)["stem"]) <= 2


def test_r_arm_reaches_right(font):
    """Le bras est allongé jusqu'à config.R_ARM_END : il ne paraît plus coupé."""
    assert abs(max(x for x, _ in _r_points(font)) - config.R_ARM_END) <= 2


def test_r_notch_deepened(font, source):
    """Encoche creusée de config.R_NOTCH × fût par rapport à Luciole."""
    from lib.geometry import measure
    expected = _r_notch_depth(source) + config.R_NOTCH * measure(source)["stem"]
    assert abs(_r_notch_depth(font) - expected) <= 2
