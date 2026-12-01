"""Chasse optique (retours du fil Hacker News : « no t », « sum », MN, GH)."""
import pytest
from fontTools.pens.boundsPen import BoundsPen

import config


def _sides(font, ch):
    gs = font.getGlyphSet()
    pen = BoundsPen(gs)
    gs[font.getBestCmap()[ord(ch)]].draw(pen)
    x0, _, x1, _ = pen.bounds
    return x0, config.CELL - x1


@pytest.mark.parametrize("ch", "HNUDGCBEKPRm")
def test_wide_letters_leave_room(font, ch):
    """Capitales droites et m : plus de blanc que MARGIN de chaque côté (ils
    se touchaient presque d'une cellule à l'autre)."""
    left, right = _sides(font, ch)
    assert min(left, right) >= config.MARGIN + 7


@pytest.mark.parametrize("ch,target", config.WIDEN.items())
def test_narrow_letters_widened(font, ch, target):
    left, right = _sides(font, ch)
    assert config.CELL - left - right >= target - 4


@pytest.mark.parametrize("ch,share", config.OPTICAL.items())
def test_optical_shift(font, ch, share):
    """Le blanc est réparti selon OPTICAL (part à gauche)."""
    left, right = _sides(font, ch)
    assert abs(left / (left + right) - share) <= 0.02

