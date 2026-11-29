"""Light heuristics about Arabic text: script ratio and dialect guess.

The dialect guess is a simple marker-word vote. It is honest about
its limits: with no marker words it answers "unknown".
"""

import re

from .tokenize import tokenize

_ARABIC_LETTER_RE = re.compile(r"[ء-يٱ-ۓ]")

# Words that strongly signal Egyptian Arabic.
EGYPTIAN_MARKERS = frozenset({
    "مش", "عايز", "عايزة", "عايزين", "عاوز", "عاوزة", "عاوزين",
    "كده", "كدا", "إيه", "ايه", "ليه", "فين", "امتى", "إمتى",
    "دلوقتي", "دلوقت", "لسه", "لسا", "برضه", "برضو", "أوي", "قوي",
    "بقى", "خلاص", "بتاع", "بتاعت", "بتوع", "جوه", "بره",
    "علشان", "عشان", "اشن", "حاجة", "حاجه", "شوية", "شويه",
    "خالص", "بجد", "تمام", "ماشي", "كمان", "تاني", "عارف", "عارفة",
    "ياعم", "ياعني", "ايوه", "أيوه", "ايوا", "لأ", "لاء",
})

# Words that strongly signal Modern Standard Arabic.
MSA_MARKERS = frozenset({
    "ليس", "الذي", "التي", "الذين", "ذلك", "تلك", "سوف", "لقد",
    "أما", "إما", "حيث", "إذ", "لدى", "نحو", "حوالي", "تقريبا",
    "تقريباً", "فإن", "كما", "ضمن", "ضد", "سوى", "عبر", "ذو",
    "ذات", "كلا", "كلتا", "بل", "منذ", "خلال", "إذن", "هكذا",
})


def arabic_ratio(text: str) -> float:
    """Fraction of the letters in *text* that are Arabic (0.0-1.0)."""
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return 0.0
    arabic = sum(1 for c in letters if _ARABIC_LETTER_RE.match(c))
    return arabic / len(letters)


def guess_dialect(text: str) -> str:
    """Guess whether *text* is Egyptian Arabic or MSA.

    Returns ``"egyptian"``, ``"msa"`` or ``"unknown"`` when the text
    has no marker words of either kind. Ties go to Egyptian, since
    MSA markers appear often in formal Egyptian writing too.
    """
    words = tokenize(text)
    egy = sum(1 for w in words if w in EGYPTIAN_MARKERS)
    msa = sum(1 for w in words if w in MSA_MARKERS)
    if egy == 0 and msa == 0:
        return "unknown"
    return "egyptian" if egy >= msa else "msa"
