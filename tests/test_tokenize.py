from nass.tokenize import sentences, tokenize


def test_arabic_words():
    assert tokenize("مرحبا بالعالم") == ["مرحبا", "بالعالم"]


def test_mixed_text_and_numbers():
    assert tokenize("عندي 3 cats") == ["عندي", "3", "cats"]


def test_punctuation_dropped():
    assert tokenize("أهلا، بالعالم!") == ["أهلا", "بالعالم"]


def test_latin_apostrophe_kept():
    assert tokenize("don't stop") == ["don't", "stop"]


def test_decimal_number_kept_whole():
    assert tokenize("pi is 3.14") == ["pi", "is", "3.14"]


def test_sentences_latin():
    assert sentences("I study. I like code! Do you?") == [
        "I study.",
        "I like code!",
        "Do you?",
    ]


def test_sentences_arabic():
    assert sentences("أنا بدرس. بحب البرمجة! وانت؟") == [
        "أنا بدرس.",
        "بحب البرمجة!",
        "وانت؟",
    ]


def test_sentences_newlines():
    assert sentences("سطر أول\nسطر تاني") == ["سطر أول", "سطر تاني"]
