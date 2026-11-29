"""Command line interface: ``nass <command> [text...]`` or piped stdin."""

import argparse
import sys

from .dialect import arabic_ratio, guess_dialect
from .normalize import normalize
from .stats import word_frequencies
from .stopwords import remove_stopwords
from .tokenize import sentences, tokenize


def _read_text(args) -> str:
    if args.text:
        return " ".join(args.text)
    data = sys.stdin.read()
    if not data.strip():
        raise SystemExit("no input: pass text as arguments or pipe it on stdin")
    return data.strip()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="nass",
        description="Small Arabic text tools: normalize, tokenize, "
                    "frequencies and a dialect guess.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("normalize", help="normalize Arabic text")
    p.add_argument("text", nargs="*")
    p.add_argument("--ya", action="store_true",
                   help="fold alef maqsura (ى) into ya (ي)")
    p.add_argument("--ta-marbuta", action="store_true",
                   help="fold ta marbuta (ة) into ha (ه)")
    p.add_argument("--digits", choices=["western", "eastern"],
                   help="convert digits to this form")

    p = sub.add_parser("tokenize", help="split text into word tokens")
    p.add_argument("text", nargs="*")
    p.add_argument("--no-stopwords", action="store_true",
                   help="drop MSA and Egyptian stopwords")

    p = sub.add_parser("sentences", help="split text into sentences")
    p.add_argument("text", nargs="*")

    p = sub.add_parser("freq", help="word frequency counts")
    p.add_argument("text", nargs="*")
    p.add_argument("--top", type=int, default=10,
                   help="how many words to show (default 10)")

    p = sub.add_parser("dialect", help="guess Egyptian vs MSA")
    p.add_argument("text", nargs="*")
    p.add_argument("--ratio", action="store_true",
                   help="also print the Arabic-letter ratio")

    args = parser.parse_args(argv)
    text = _read_text(args)

    if args.command == "normalize":
        print(normalize(text, ya=args.ya, ta_marbuta=args.ta_marbuta,
                        digits=args.digits))
    elif args.command == "tokenize":
        tokens = tokenize(text)
        if args.no_stopwords:
            tokens = remove_stopwords(tokens)
        print("\n".join(tokens))
    elif args.command == "sentences":
        print("\n".join(sentences(text)))
    elif args.command == "freq":
        for word, n in word_frequencies(text, top=args.top):
            print(f"{n}\t{word}")
    elif args.command == "dialect":
        print(guess_dialect(text))
        if args.ratio:
            print(f"arabic_ratio={arabic_ratio(text):.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
