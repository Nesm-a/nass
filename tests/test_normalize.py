from nass.normalize import (
    normalize,
    normalize_alef,
    normalize_digits,
    normalize_ta_marbuta,
    normalize_whitespace,
    normalize_ya,
    remove_diacritics,
    remove_tatweel,
)


def test_remove_diacritics():
    assert remove_diacritics("السَّلَامُ عَلَيْكُمْ") == "السلام عليكم"


def test_remove_diacritics_keeps_tatweel():
    assert remove_diacritics("العربيـــة") == "العربيـــة"


def test_remove_tatweel():
    assert remove_tatweel("العربيـــة") == "العربية"


def test_normalize_alef():
    assert normalize_alef("أحمد إبراهيم آية ٱلله") == "احمد ابراهيم اية الله"


def test_normalize_ya():
    assert normalize_ya("على موسى") == "علي موسي"


def test_normalize_ta_marbuta():
    assert normalize_ta_marbuta("مدرسة جميلة") == "مدرسه جميله"


def test_digits_to_western():
    assert normalize_digits("سنة ٢٠٢٦") == "سنة 2026"


def test_digits_to_eastern():
    assert normalize_digits("سنة 2026", "eastern") == "سنة ٢٠٢٦"


def test_digits_bad_target():
    import pytest

    with pytest.raises(ValueError):
        normalize_digits("123", "roman")


def test_whitespace():
    assert normalize_whitespace("  أهلا   بالعالم\n") == "أهلا بالعالم"


def test_full_pipeline_defaults():
    text = "  السَّلَامُ  عَلَيْكُمْ  "
    assert normalize(text) == "السلام عليكم"


def test_full_pipeline_optional_folds_off_by_default():
    # ya and ta marbuta folding is opt-in
    assert normalize("مدرسة على") == "مدرسة على"
    assert normalize("مدرسة على", ya=True, ta_marbuta=True) == "مدرسه علي"
