"""Stopword lists for Modern Standard Arabic and Egyptian Arabic.

The lists are hand-picked and intentionally small: high-frequency
function words that almost never carry search or classification
signal. They are sets, so lookups are O(1).
"""

MSA_STOPWORDS = frozenset({
    "في", "من", "على", "إلى", "عن", "أن", "إن", "كان", "كانت", "قد",
    "لقد", "هذا", "هذه", "ذلك", "تلك", "الذي", "التي", "الذين",
    "هو", "هي", "هم", "هن", "نحن", "أنا", "أنت", "أنتم", "أنتن",
    "ما", "لا", "لم", "لن", "إذا", "ثم", "أو", "و", "ب", "ل", "ك",
    "كل", "بعض", "غير", "بين", "عند", "قبل", "بعد", "فوق", "تحت",
    "مع", "حتى", "منذ", "خلال", "أمام", "خلف", "دون", "لدى", "ليس",
    "أي", "أيضا", "أيضاً", "فقط", "جدا", "جداً", "هنا", "هناك", "الآن",
    "كيف", "متى", "أين", "لماذا", "ماذا", "هل", "يا", "به", "بها",
    "له", "لها", "إليه", "إليها", "فيه", "فيها", "منه", "منها",
    "عليه", "عليها", "سوف", "بل", "لكن", "إما", "كما", "مثل",
})

EGYPTIAN_STOPWORDS = frozenset({
    "يعني", "بقى", "كده", "كدا", "أوي", "قوي", "برضه", "برضو",
    "خلاص", "بس", "ليه", "إيه", "ايه", "إزاي", "ازاي", "فين",
    "امتى", "إمتى", "دلوقتي", "دلوقت", "لسه", "لسا", "تاني", "كمان",
    "ده", "دي", "دول", "بتاع", "بتاعت", "بتوع",
    "عايز", "عايزة", "عايزين", "عاوز", "عاوزة", "عاوزين", "مش",
    "علشان", "عشان", "اشن", "أشن", "جوه", "بره",
    "كويس", "حلو", "تمام", "ماشي", "اه", "أه", "ايوه", "أيوه",
    "ايوا", "لأ", "لاء", "حاجة", "حاجه", "شوية", "شويه",
    "كتير", "خالص", "بجد", "فعلا", "فعلاً", "طب", "طيب", "بص",
    "ياريت", "هو", "هي", "ولا",
})

_DIALECTS = {"msa": MSA_STOPWORDS, "egyptian": EGYPTIAN_STOPWORDS}


def is_stopword(word: str, dialect: str = "any") -> bool:
    """Check whether *word* is a stopword.

    ``dialect`` is ``"msa"``, ``"egyptian"`` or ``"any"`` (default).
    """
    if dialect == "any":
        return word in MSA_STOPWORDS or word in EGYPTIAN_STOPWORDS
    if dialect in _DIALECTS:
        return word in _DIALECTS[dialect]
    raise ValueError("dialect must be 'msa', 'egyptian' or 'any'")


def remove_stopwords(tokens: list[str], dialect: str = "any") -> list[str]:
    """Return *tokens* without the stopwords of *dialect*."""
    return [t for t in tokens if not is_stopword(t, dialect)]
