"""Normalization helpers for Arabic text.

Every function is pure: it takes a string and returns a new string.
The :func:`normalize` pipeline combines the individual steps with
switches, so callers pick exactly the folding they need.
"""

import re

# Alef variants with hamza/madda and the Koranic alef -> bare alef.
_ALEF_MAP = str.maketrans({
    "أ": "ا",  # alef with hamza above
    "إ": "ا",  # alef with hamza below
    "آ": "ا",  # alef with madda
    "ٱ": "ا",  # alef wasla
})

# Tashkeel (harakat), tanween, small signs and Koranic annotation marks.
_DIACRITICS_RE = re.compile(
    "["
    "ؐ-ؚ"  # Arabic sign marks
    "ً-ٟ"  # tanween, harakat, small marks
    "ٰ"          # superscript alef
    "ۖ-ۭ"  # Koranic annotation signs
    "]"
)

_TATWEEL = "ـ"

_EASTERN_DIGITS = "٠١٢٣٤٥٦٧٨٩"
_WESTERN_DIGITS = "0123456789"
_TO_WESTERN = str.maketrans(_EASTERN_DIGITS, _WESTERN_DIGITS)
_TO_EASTERN = str.maketrans(_WESTERN_DIGITS, _EASTERN_DIGITS)

_WHITESPACE_RE = re.compile(r"\s+")


def remove_diacritics(text: str) -> str:
    """Strip tashkeel and other Arabic combining marks from *text*.

    Tatweel (kashida) is kept; use :func:`remove_tatweel` for that.
    """
    return _DIACRITICS_RE.sub("", text)


def remove_tatweel(text: str) -> str:
    """Remove the kashida/tatweel elongation character (ـ)."""
    return text.replace(_TATWEEL, "")


def normalize_alef(text: str) -> str:
    """Fold alef variants (أ إ آ ٱ) into a bare alef (ا)."""
    return text.translate(_ALEF_MAP)


def normalize_ya(text: str) -> str:
    """Fold alef maqsura (ى) into ya (ي)."""
    return text.replace("ى", "ي")


def normalize_ta_marbuta(text: str) -> str:
    """Fold ta marbuta (ة) into ha (ه)."""
    return text.replace("ة", "ه")


def normalize_digits(text: str, target: str = "western") -> str:
    """Convert between Eastern (٠-٩) and Western (0-9) digits.

    ``target`` is ``"western"`` or ``"eastern"``.
    """
    if target == "western":
        return text.translate(_TO_WESTERN)
    if target == "eastern":
        return text.translate(_TO_EASTERN)
    raise ValueError("target must be 'western' or 'eastern'")


def normalize_whitespace(text: str) -> str:
    """Collapse every run of whitespace to one space and strip the ends."""
    return _WHITESPACE_RE.sub(" ", text).strip()


def normalize(
    text: str,
    *,
    alef: bool = True,
    ya: bool = False,
    ta_marbuta: bool = False,
    diacritics: bool = True,
    tatweel: bool = True,
    digits: str | None = None,
    whitespace: bool = True,
) -> str:
    """Run the full normalization pipeline on *text*.

    The defaults give the common search/indexing normalization: strip
    diacritics and tatweel, fold alef variants, collapse whitespace.
    ``ya`` and ``ta_marbuta`` folding is off by default because it
    loses information some applications care about. ``digits`` may be
    ``"western"`` or ``"eastern"``; ``None`` leaves digits alone.
    """
    if diacritics:
        text = remove_diacritics(text)
    if tatweel:
        text = remove_tatweel(text)
    if alef:
        text = normalize_alef(text)
    if ya:
        text = normalize_ya(text)
    if ta_marbuta:
        text = normalize_ta_marbuta(text)
    if digits is not None:
        text = normalize_digits(text, digits)
    if whitespace:
        text = normalize_whitespace(text)
    return text
