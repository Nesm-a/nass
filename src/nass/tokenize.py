"""Word and sentence tokenizers for mixed Arabic/Latin text."""

import re

# An Arabic word, a Latin word (apostrophes kept), or a number.
_WORD_RE = re.compile(
    r"[ء-غف-ي٠-٩ٱ-ۓ]+"           # Arabic word
    r"|[A-Za-z]+(?:['’][A-Za-z]+)*"  # Latin word
    r"|\d+(?:[.,/:]\d+)*"                  # number
)

# Split after Latin/Arabic sentence enders, or on newlines.
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!؟?…۔])\s+|\n+")


def tokenize(text: str) -> list[str]:
    """Split *text* into word tokens. Punctuation is dropped.

    Arabic words, Latin words and numbers are each kept whole, so
    mixed text like "عندي 3 cats" gives ["عندي", "3", "cats"].
    """
    return _WORD_RE.findall(text)


def sentences(text: str) -> list[str]:
    """Split *text* into sentences on Arabic and Latin sentence enders."""
    parts = _SENTENCE_SPLIT_RE.split(text.strip())
    return [p.strip() for p in parts if p.strip()]
