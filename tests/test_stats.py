from nass.stats import count_sentences, count_words, word_frequencies


def test_word_frequencies():
    assert word_frequencies("مرحبا مرحبا عالم") == [("مرحبا", 2), ("عالم", 1)]


def test_word_frequencies_top():
    assert word_frequencies("a b a c a b", top=1) == [("a", 3)]


def test_count_words():
    assert count_words("واحد اتنين تلاتة") == 3


def test_count_sentences():
    assert count_sentences("أول. تاني! تالت؟") == 3
