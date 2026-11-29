import subprocess
import sys


def run_cli(*args, stdin_text=None):
    return subprocess.run(
        [sys.executable, "-m", "nass", *args],
        input=stdin_text,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def test_normalize_args():
    assert run_cli("normalize", "أحمد") == "احمد"


def test_normalize_stdin_and_digits():
    out = run_cli("normalize", "--digits", "western", stdin_text="سنة ٢٠٢٦")
    assert out == "سنة 2026"


def test_tokenize_no_stopwords():
    out = run_cli("tokenize", "--no-stopwords", "أنا في البيت")
    assert out.splitlines() == ["البيت"]


def test_freq():
    out = run_cli("freq", "مرحبا مرحبا عالم")
    assert out.splitlines()[0].endswith("مرحبا")


def test_dialect():
    assert run_cli("dialect", "أنا مش عايز أروح").startswith("egyptian")
