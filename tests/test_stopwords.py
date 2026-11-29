import pytest

from nass.stopwords import is_stopword, remove_stopwords
from nass.tokenize import tokenize


def test_msa_stopword():
    assert is_stopword("في")
    assert is_stopword("الذي", "msa")


def test_egyptian_stopword():
    assert is_stopword("مش")
    assert is_stopword("دلوقتي", "egyptian")


def test_not_a_stopword():
    assert not is_stopword("برمجة")


def test_bad_dialect():
    with pytest.raises(ValueError):
        is_stopword("في", "gulf")


def test_remove_stopwords():
    tokens = tokenize("أنا في البيت")
    assert remove_stopwords(tokens) == ["البيت"]


def test_remove_stopwords_dialect_scoped():
    # "مش" is Egyptian, so it stays when only MSA words are removed
    assert remove_stopwords(tokenize("أنا مش هنا"), "msa") == ["مش"]
