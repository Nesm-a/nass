"""nass - small Arabic text tools.

Normalization, tokenization, stopword removal and light heuristics
for Modern Standard Arabic and Egyptian Arabic.
"""

from .normalize import (
    normalize,
    normalize_alef,
    normalize_digits,
    normalize_ta_marbuta,
    normalize_whitespace,
    normalize_ya,
    remove_diacritics,
    remove_tatweel,
)
from .tokenize import sentences, tokenize
from .stopwords import (
    EGYPTIAN_STOPWORDS,
    MSA_STOPWORDS,
    is_stopword,
    remove_stopwords,
)
from .dialect import arabic_ratio, guess_dialect
from .stats import count_sentences, count_words, word_frequencies

__version__ = "0.1.0"

__all__ = [
    "normalize",
    "normalize_alef",
    "normalize_digits",
    "normalize_ta_marbuta",
    "normalize_whitespace",
    "normalize_ya",
    "remove_diacritics",
    "remove_tatweel",
    "tokenize",
    "sentences",
    "MSA_STOPWORDS",
    "EGYPTIAN_STOPWORDS",
    "is_stopword",
    "remove_stopwords",
    "arabic_ratio",
    "guess_dialect",
    "count_words",
    "count_sentences",
    "word_frequencies",
    "__version__",
]
