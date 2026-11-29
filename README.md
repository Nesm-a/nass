# nass

Small Arabic text tools in Python: normalization, tokenization,
stopword removal (Modern Standard + Egyptian Arabic), word
frequencies and a simple Egyptian-vs-MSA guess. No dependencies
beyond the standard library.

"nass" (نص) is Arabic for "text".

## Status

Early and small. I started this in November 2026 as my first real
open-source package while learning NLP, and it has no external users
yet. I built it with help from AI pair-programming (Claude), and I'd
rather say that plainly. Issues and pull requests are welcome.

## Install

```bash
pip install -e .
```

## Quick start

```python
from nass import normalize, tokenize, remove_stopwords, guess_dialect

normalize("السَّلَامُ عَلَيْكُمْ")
# 'السلام عليكم'  (diacritics stripped, alef variants folded)

normalize("مدرسة على", ya=True, ta_marbuta=True)
# 'مدرسه علي'  (optional lossy folds, off by default)

tokenize("عندي 3 cats")
# ['عندي', '3', 'cats']

remove_stopwords(tokenize("أنا مش عايز أروح دلوقتي"))
# ['أروح']

guess_dialect("أنا مش عايز أروح دلوقتي")
# 'egyptian'
```

## Command line

The same tools are on the CLI as `nass` (or `python -m nass`).
Text comes from arguments or from stdin.

```bash
$ nass normalize "أحمد إبراهيم"
احمد ابراهيم

$ echo "سنة ٢٠٢٦" | nass normalize --digits western
سنة 2026

$ nass tokenize --no-stopwords "أنا في البيت"
البيت

$ nass freq --top 3 "مرحبا مرحبا عالم"
2	مرحبا
1	عالم

$ nass dialect "أنا مش عايز أروح دلوقتي"
egyptian
```

## What it does

- **normalize** - strip tashkeel and tatweel, fold alef variants
  (أ إ آ ٱ to ا), optional alef-maqsura and ta-marbuta folds,
  Eastern/Western digit conversion, whitespace cleanup. Each fold is
  a separate switch because some of them lose information.
- **tokenize / sentences** - word tokens and sentence splits that
  handle mixed Arabic/Latin text and keep numbers whole.
- **stopwords** - small hand-picked lists for MSA and Egyptian
  Arabic, usable together or per dialect.
- **dialect** - a marker-word vote between Egyptian Arabic and MSA
  that answers "unknown" when it has nothing to go on, plus an
  Arabic-letter ratio.
- **stats** - word frequencies, word and sentence counts.

It does not do stemming or morphology yet; see the roadmap.

## Roadmap

- Light stemming (strip common prefixes/suffixes)
- Better dialect scoring with character n-grams
- `pyproject` polish and a PyPI release once the API settles

## Development

```bash
pip install -e . pytest
pytest -q
```

Tests run on GitHub Actions for Python 3.9-3.12.

## License

MIT - see [LICENSE](LICENSE).
