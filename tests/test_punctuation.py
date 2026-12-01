"""Guillemets droits et signes de groupement (retours du fil Hacker News)."""
import pytest

import config
from lib.accents import glyph_contours
from lib.symbols import RAISED


def _bounds(contours):
    pts = [p for c in contours for p in c]
    return (min(p[0] for p in pts), min(p[1] for p in pts),
            max(p[0] for p in pts), max(p[1] for p in pts))


def _middle_at(contour, y):
    xs = [x for x, py in contour if py == y]
    return (min(xs) + max(xs)) / 2


def _is_upright(contour):
    """Trait vertical : milieu du haut au-dessus du milieu du bas."""
    _, y0, _, y1 = _bounds([contour])
    return abs(_middle_at(contour, y1) - _middle_at(contour, y0)) <= 1


@pytest.mark.parametrize("straight,curly,strokes", [
    ("quotesingle", "quoteright", 1), ("quotedbl", "quotedblright", 2)])
def test_straight_quotes_are_upright_and_distinct(font, straight, curly, strokes):
    """' et " sont des traits verticaux, centrés dans la cellule : dans
    Luciole, ce sont les mêmes coins inclinés que ’ et ”, si bien qu'on ne
    distingue pas 'a' de ’a’ dans du code."""
    contours = glyph_contours(font, straight)
    assert len(contours) == strokes
    assert all(_is_upright(c) for c in contours)
    x0, _, x1, _ = _bounds(contours)
    assert abs((x0 + x1) / 2 - config.CELL / 2) <= 1
    assert contours != glyph_contours(font, curly)


@pytest.mark.parametrize("name", ["quotesingle", "quotedbl"])
def test_straight_quotes_keep_source_height(font, source, name):
    """Même hauteur que les guillemets de Luciole (474 → 769)."""
    _, y0, _, y1 = _bounds(glyph_contours(font, name))
    _, s0, _, s1 = _bounds(glyph_contours(source, name))
    assert (y0, y1) == (s0, s1)


@pytest.mark.parametrize("name", RAISED)
def test_brackets_centered_on_cap_height(font, source, name):
    """( ) [ ] { } | : centrés sur la mi-hauteur des capitales, comme les
    variantes .cap de Luciole ; ils dépassaient de 224 sous la ligne de base
    mais seulement de 28 au-dessus des capitales. Longueur inchangée."""
    cap = font["glyf"]["H"].yMax
    _, y0, _, y1 = _bounds(glyph_contours(font, name))
    _, s0, _, s1 = _bounds(glyph_contours(source, name))
    assert abs((y0 + y1) / 2 - cap / 2) <= 1
    assert abs((y1 - y0) - (s1 - s0)) <= 2


def test_modifier_apostrophe_mapped(font):
    """ʼ (U+02BC, apostrophe-lettre), absent de Luciole, partait vers une
    police de secours : il prend le dessin de ’, comme c'est l'usage."""
    assert font.getBestCmap().get(0x02BC) == "quoteright"


@pytest.mark.parametrize("ch", "çÇşŞ")
def test_cedilla_attached_and_long(font, ch):
    """Cédille soudée (comme dans Luciole), mais descendue jusqu'à
    CEDILLA_DEPTH : courte (−179), elle se confondait avec la lettre."""
    contours = glyph_contours(font, font.getBestCmap()[ord(ch)])
    assert len(contours) == 1
    assert abs(_bounds(contours)[1] - config.CEDILLA_DEPTH) <= 2
