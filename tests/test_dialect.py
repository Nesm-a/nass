from nass.dialect import arabic_ratio, guess_dialect


def test_egyptian():
    assert guess_dialect("أنا مش عايز أروح دلوقتي") == "egyptian"


def test_msa():
    assert guess_dialect("ليس هذا الذي أردت بل ذلك") == "msa"


def test_unknown_when_no_markers():
    assert guess_dialect("برمجة حاسوب جامعة") == "unknown"


def test_arabic_ratio_half():
    assert arabic_ratio("مرحبا hello") == 0.5


def test_arabic_ratio_empty():
    assert arabic_ratio("123 !") == 0.0
