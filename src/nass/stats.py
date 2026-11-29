"""Frequency and counting helpers."""

from collections import Counter

from .tokenize import sentences, tokenize


def word_frequencies(text: str, top: int | None = None) -> list[tuple[str, int]]:
    """Count word frequencies in *text*.

    Returns a list of ``(word, count)`` pairs, most frequent first.
    ``top`` limits how many pairs come back.
    """
    counts = Counter(tokenize(text))
    return counts.most_common(top)


def count_words(text: str) -> int:
    """Number of word tokens in *text*."""
    return len(tokenize(text))


def count_sentences(text: str) -> int:
    """Number of sentences in *text*."""
    return len(sentences(text))
